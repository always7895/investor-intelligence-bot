"""System One question store and drain, measured kinds, the consumers of the answers, and the steps that no longer ask a model."""
import json
import random
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import core_primitives as cp  # noqa: E402
import dynamic_pool as dp  # noqa: E402
import global_universe as gu  # noqa: E402
import serenity_archetypes as sa  # noqa: E402
import v342_cycle as cycle  # noqa: E402
import v342_sec_seal as seal  # noqa: E402
import v345_collect as collect  # noqa: E402

LABELS = ("GOOD", "BAD", "UNCLEAR")
KIND = {"enabled": True, "version": 1, "max_chars": 400, "threshold": 0.9, "alone": {}, "harmful": ["BAD"], "instructions": "?", "criteria": {x: x for x in LABELS}}


@pytest.fixture
def store(tmp_path, monkeypatch):
    """An empty question store, two fake engines and a call log."""
    for name in ("B33_NO_MODEL", "B37_OFFLINE_NO_NETWORK", "II_FAST_CACHE_DISABLE", "II_S1_CACHE_ONLY"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("II_FAST_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(cp, "_S1_DB", [None, None])
    kinds = {"demo": dict(KIND), "alone": dict(KIND, alone={"reasoner": 0.95}), "off": dict(KIND, enabled=False)}
    monkeypatch.setattr(cp, "s1_kinds", lambda: kinds)
    engines = {"reasoner": {"base_url": "r", "model": "nemotron"}, "vision_vl": {"base_url": "v", "model": "piccolo"}}
    calls, answers = [], {}

    def call(engine, payload, meta, **_):
        calls.append((engine["model"], payload["state"]["text"]))
        p = answers.get((engine["model"], payload["state"]["text"]))
        return None if p is None else {"a": {"probabilities": p}}

    monkeypatch.setattr(cp, "_call_s1_engine", call)
    monkeypatch.setattr(cp, "detect_system_one", lambda *a, **k: {"hardware": {"free_ram_gb": 99.0}, "reasoner": engines.get("reasoner"), "vision_vl": engines.get("vision_vl")})
    monkeypatch.setattr(cp, "ensure_system_one_live", lambda *a, **k: cp.detect_system_one())
    yield type("Store", (), {"root": tmp_path / "root", "kinds": kinds, "engines": engines, "calls": calls, "answers": answers})
    cp._s1_db_close()


def rows(store, columns="kind,status,answer,tries,retry_at"):
    return cp._s1_cache_db(store.root, lambda con: con.execute(f"SELECT {columns} FROM s1_questions ORDER BY added,k").fetchall())


def spread(label, top):
    return {x: top if x == label else (1 - top) / 2 for x in LABELS}


def test_an_answer_needs_two_sure_engines_that_agree(store):
    rng = random.Random(195)
    want = {}
    for i in range(150):
        text = f"case {i}"
        a, b = rng.choice(LABELS), rng.choice(LABELS)
        pa, pb = rng.uniform(0.86, 1), rng.uniform(0.86, 1)
        store.answers.update({("nemotron", text): spread(a, pa), ("piccolo", text): spread(b, pb)})
        want[text] = a if a == b != "UNCLEAR" and min(pa, pb) >= 0.9 else None
        assert cp.s1_ask("demo", {"text": text}, root=store.root) is None
    out = cp.s1_drain(store.root, 999)
    assert out["asked"] == 150 and out["queue"] == 0 and out["accepted"] == sum(v is not None for v in want.values()) > 5
    assert out["accepted"] + out["review"] == 150
    store.calls.clear()
    assert {t: cp.s1_ask("demo", {"text": t}, root=store.root) for t in want} == want
    assert cp.s1_drain(store.root, 999)["asked"] == 0 and not store.calls
    assert {t: cp.s1_answer(cp.s1_key("demo", {"text": t}), root=store.root) for t in want} == want


def test_one_engine_waits_for_the_other_unless_its_precision_allows_it(store):
    vision = store.engines.pop("vision_vl")
    store.answers.update({(m, t): spread("GOOD", 0.96) for m in ("nemotron", "piccolo") for t in ("x", "y")})
    cp.s1_ask("demo", {"text": "x"}, root=store.root)
    cp.s1_ask("alone", {"text": "y"}, root=store.root)
    assert cp.s1_drain(store.root, 999)["accepted"] == 1
    assert cp.s1_ask("alone", {"text": "y"}, root=store.root) == "GOOD" and cp.s1_ask("demo", {"text": "x"}, root=store.root) is None
    store.engines["vision_vl"] = vision
    store.calls.clear()
    cp.s1_drain(store.root, 999)
    assert store.calls == [("piccolo", "x")] and cp.s1_ask("demo", {"text": "x"}, root=store.root) == "GOOD"


def test_failed_calls_back_off_and_never_raise(store, monkeypatch):
    cp.s1_ask("demo", {"text": "dead"}, root=store.root)
    clock = [1_800_000_000]
    monkeypatch.setattr(cp.time, "time", lambda: clock[0])
    cp.s1_ask("demo", {"text": "dead"}, root=store.root)
    waits = []
    for _ in range(3):
        assert cp.s1_drain(store.root, 999)["failed"] == 1
        store.calls.clear()
        assert cp.s1_drain(store.root, 999)["asked"] == 0 and not store.calls
        waits.append(rows(store)[0][4] - clock[0])
        clock[0] += waits[-1] + 1
        cp.s1_ask("demo", {"text": "dead"}, root=store.root)
    assert waits == [7200, 14400, 7 * 86400]
    monkeypatch.setattr(cp, "_s1_cache_db", lambda *a: 1 / 0)
    assert cp.s1_ask("demo", {"text": "z"}, root=store.root) is None


def test_switched_off_and_unknown_kinds_are_never_queued(store):
    assert cp.s1_ask("off", {"text": "a"}, root=store.root) is cp.s1_ask("nothing", {"text": "a"}, root=store.root) is None
    assert cp.s1_key("off", {"text": "a"}) is None and cp.s1_answer(None, root=store.root) is None
    assert rows(store) == []


def test_limits_versions_and_age(store, monkeypatch):
    monkeypatch.setattr(cp, "S1_QUEUE_MAX", 5)
    store.engines.clear()
    for i in range(12):
        cp.s1_ask("demo", {"text": str(i)}, priority=i % 4, root=store.root)
    cp.s1_drain(store.root, 999)
    assert sorted(p for p, in rows(store, "priority")) == [0, 0, 0, 1, 1]
    store.kinds["demo"]["version"] = 2
    cp.s1_ask("demo", {"text": "0"}, root=store.root)
    cp.s1_drain(store.root, 999)
    assert rows(store, "version") == [(2,)]
    now = cp.time.time()
    monkeypatch.setattr(cp.time, "time", lambda: now + 15 * 86400)
    cp.s1_drain(store.root, 999)
    assert rows(store) == []


def test_only_the_own_engine_is_started_and_stopped(store, monkeypatch):
    started, stopped = [], []
    monkeypatch.setattr(cp, "ensure_system_one_live", lambda role, **k: started.append((role, k["allow_spawn"])) or cp.detect_system_one())
    monkeypatch.setattr(cp, "shutdown_spawned_system_one", lambda: stopped.append(1))
    store.answers.update({("nemotron", "a"): spread("GOOD", 1.0), ("piccolo", "a"): spread("GOOD", 1.0)})
    cp.s1_ask("demo", {"text": "a"}, root=store.root)
    reasoner = store.engines.pop("reasoner")
    cp.s1_drain(store.root, 100)
    assert not started, "too little time to load a model"
    cp.s1_drain(store.root, 600)
    assert started == [("reasoner", True)]
    store.engines["reasoner"] = reasoner
    cp.s1_drain(store.root, 600)
    assert len(started) == 1 and len(stopped) == 3
    assert cp.s1_ask("demo", {"text": "a"}, root=store.root) == "GOOD"


def test_the_drain_writes_one_log_line(tmp_path, monkeypatch):
    log = tmp_path / "data/v342-publication/run.log"
    monkeypatch.setattr(cp, "s1_drain", lambda root, seconds: {"asked": 7, "accepted": 4, "review": 2, "failed": 1, "queue": 3, "engines": {"reasoner": 12.5, "vision_vl": None}})
    collect.drain_system_one(tmp_path, 60)
    monkeypatch.setattr(cp, "s1_drain", lambda *a: 1 / 0)
    collect.drain_system_one(tmp_path, 60)
    lines = [x.split("\t")[1:] for x in log.read_text(encoding="utf-8").splitlines()]
    assert lines == [["s1_drain", "OK", "asked=7:accepted=4:review=2:failed=1:queue=3:reasoner=12.5s:vision_vl=Nones"], ["s1_drain", "FAILED", ""]]


def test_numbers_are_decided_without_a_model(tmp_path, monkeypatch):
    monkeypatch.setattr(cp, "system_one_decide", lambda *a, **k: pytest.fail("a model was asked"))
    monkeypatch.setattr(cp, "detect_system_one", lambda *a, **k: pytest.fail("the engines were probed"))
    now = datetime(2026, 12, 23, 12, tzinfo=timezone.utc)
    order = collect.prioritize_offslot_collectors(tmp_path, collect.COLLECTOR_ORDER, now)
    late = [collect.overdue(tmp_path, c, now) for c in order]
    assert sorted(order) == sorted(collect.COLLECTOR_ORDER) and late == sorted(late, reverse=True)
    raw = [{"symbol": "ZZZ", "published_on": "2026-12-22", "form": "8-K", "headline_zh": "", "official_url": "https://www.sec.gov/Archives/edgar/data/1/000000000126000001/ex99-1.htm"}]
    assert all("8-K" in e[2] for e in seal.classify_filing_events(tmp_path, raw, now, {}))
    audit = seal.audit_sealed_cards(tmp_path, {"members": [{"symbol": "ZZZ"}]}, {}, {}, {"ZZZ": {"c6": ["UNKNOWN"]}}, now)
    assert audit["flagged_count"] in (0, 1) and set(audit) == {"checked", "flagged_count", "flagged"}
    assert cycle._s1_publish_gate(tmp_path, tmp_path)["status"] == "SKIPPED"


RECORDED = json.loads((ROOT / "tests/fixtures/system-one-v1.json").read_text(encoding="utf-8"))


def test_enabled_kinds_meet_the_measured_bar():
    """Replays the recorded engine answers through the shipped rule and thresholds."""
    for kind, cfg in cp.s1_kinds().items():
        cases = [c for c in RECORDED["cases"] if c["kind"] == kind and c["version"] == cfg["version"]]
        assert all(c["label"] in cfg["criteria"] for c in cases)
        if not cfg["enabled"]:
            continue
        assert len(cases) >= 40, kind
        for roles in (("reasoner", "vision_vl"), ("reasoner",), ("vision_vl",)):
            if len(roles) == 1 and roles[0] in cfg["alone"]:
                assert sum(roles[0] in c for c in cases) >= 40, (kind, roles)
            got = [(c["label"], cp.s1_verdict(cfg, {r: c[r] for r in roles})[1]) for c in cases if all(r in c for r in roles)]
            got = [(label, answer) for label, answer in got if answer]
            assert sum(a == b for a, b in got) >= 0.97 * len(got), (kind, roles)
            assert not [x for x in got if x[0] in cfg["harmful"] and x[1] != x[0]], (kind, roles)


def test_a_slow_engine_exit_does_not_lose_the_drain(store, monkeypatch):
    """Seen on a busy PC: the terminated engine took longer than the five second wait."""
    class Slow:
        poll = staticmethod(lambda: None)
        terminate = staticmethod(lambda: None)

        def wait(self, timeout):
            raise cp.subprocess.TimeoutExpired("llama-server", timeout)

    monkeypatch.setattr(cp, "_S1_SPAWNED", {"reasoner": {"proc": Slow(), "base_url": "r"}})
    store.answers.update({(m, "a"): spread("GOOD", 1.0) for m in ("nemotron", "piccolo")})
    cp.s1_ask("demo", {"text": "a"}, root=store.root)
    assert cp.s1_drain(store.root, 600)["accepted"] == 1 and cp._S1_SPAWNED == {}


# --- consumers ---------------------------------------------------------------------------------------------------
TODAY = date(2026, 12, 23)


@pytest.fixture
def live(tmp_path, monkeypatch):
    """The real kinds and an empty store; `answer` settles every open question like a drain would."""
    for name in ("B33_NO_MODEL", "II_FAST_CACHE_DISABLE"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("II_FAST_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(cp, "_S1_DB", [None, None])
    monkeypatch.setattr(cp, "detect_system_one", lambda *a, **k: pytest.fail("a caller looked for an engine"))

    def answer(choose):
        """choose(state) gives the label; None leaves the engines in disagreement. Returns the questions."""
        open_rows = cp._s1_cache_db(None, lambda con: con.execute("SELECT k,kind,state FROM s1_questions WHERE status='WAIT'").fetchall())
        states = [(kind, json.loads(state)) for _, kind, state in open_rows]
        for (key, _, _), (_, state) in zip(open_rows, states):
            label = choose(state)
            cp._s1_cache_db(None, lambda con: con.execute("UPDATE s1_questions SET status=?,answer=? WHERE k=?", ("ACCEPTED" if label else "REVIEW", label, key)))
        return states

    yield answer
    cp._s1_db_close()


def ago(days):
    return (TODAY - timedelta(days)).isoformat()


def filings(*rows, **more):
    """SEC submissions columns from (form, filed, items) rows; row n has the document <n>.htm."""
    return {"form": [r[0] for r in rows], "filingDate": [r[1] for r in rows], "items": [r[2] for r in rows],
            "accessionNumber": [f"0000000001-26-{n:06d}" for n in range(len(rows))], "primaryDocument": [f"{n}.htm" for n in range(len(rows))], **more}


def pages(*texts):
    return lambda url: texts[int(re.search(r"(\d+)\.htm$", url)[1])].encode() if url.endswith(".htm") else b"{}"


def unread(url):
    raise AssertionError(f"read again: {url}")


def record(recent, get, old=None):
    """One collector run through JSON, as the cache file does it."""
    return json.loads(json.dumps(collect._m7(recent, 1, TODAY, get, None, old)))


def shown(rec):
    """What the pool and the cards read; the other fields are the collector's own notes."""
    return {k: v for k, v in rec.items() if k in ("on", "ma", "k8", "kl", "atm")}


LISTING = "Item 3.01 Notice of Delisting or Failure to Satisfy a Continued Listing Rule or Standard; Transfer of Listing. "


@pytest.mark.parametrize("code,label,days,dropped", [
    ("3.01", "TRANSFER", 1, True), ("3.01", "REGAINED", 1, True), ("3.01", "GOVERNANCE", 1, True), ("3.01", "DEFICIENCY", 90, False), ("3.01", None, 90, False),
    ("3.01", "DEAL", 29, False), ("3.01", "DEAL", 30, True),  # a sold company may still wait for its Form 25
    ("2.04", "REDEMPTION", 1, True), ("2.04", "DEAL", 40, True), ("2.04", "DEFAULT", 90, False)])
def test_an_8k_code_falls_only_on_a_harmless_answer(live, code, label, days, dropped):
    recent = filings(("8-K", ago(days), code + ",9.01"))
    today = record(recent, pages(f"Cover. {LISTING if code == '3.01' else 'Item 2.04 Triggering Events. '}The company reports a matter. Item 9.01 Exhibits."))
    assert [row[2] for row in today["kl"]] == [code]
    assert shown(record(recent, unread, today)) == shown(today), "no answer changes nothing"
    (kind, state), = live(lambda state: label)
    assert kind == "filing_" + code.replace(".", "") and "reports a matter" in state["text"] and "Exhibits" not in state["text"]
    later = record(recent, unread, today)
    assert shown(later) == ({} if dropped else shown(today))


def test_a_text_rule_verdict_needs_no_model(live):
    text = LISTING + "The board approved to voluntarily withdraw the listing and transfer the listing to the Nasdaq Stock Market."
    assert "kl" not in record(filings(("8-K", ago(3), "3.01")), pages(text)) and live(lambda s: "DEFICIENCY") == []


def gate(rec):
    """What the pool's dilution gate takes from a record."""
    return dp._ac(type("Inp", (), {"filings": {"ZZZ": rec}})(), "ZZZ", None, 10.0, TODAY)


def test_a_model_names_an_atm_programme_on_the_card_only(live):
    plain_offer = "Prospectus supplement. Shares sold from time to time under an Open Market Sale Agreement. " * 3
    bond = "Prospectus supplement. $500,000,000 5.10% Senior Notes due 2036."
    recent = filings(("424B5", ago(5), ""), ("424B5", ago(9), ""))
    today = record(recent, pages(bond, plain_offer))
    assert today["atm"]["p"] == [ago(5), "1/000000000126000000/0.htm", 0, None]
    assert shown(record(recent, unread, today)) == shown(today)
    assert len(live(lambda s: "ATM" if "from time to time" in s["text"] else "DEBT")) == 2
    later = record(recent, unread, today)
    assert later["atm"]["p"] == [ago(9), "1/000000000126000001/1.htm", 1, None], "flag for the card, no amount"
    assert gate(later) == gate(today) and gate(today)["has_atm"] is False, "a model never puts dilution into the gate"
    by_rule = record(filings(("424B5", ago(1), ""), *zip(*[recent[k] for k in ("form", "filingDate", "items")])),
                     pages("Up to $125,000,000 at-the-market offering.", bond, plain_offer), None)
    assert by_rule["atm"]["p"][2:] == [1, 125e6] and "s1" not in by_rule["atm"] and gate(by_rule)["has_atm"] is True


def test_an_atm_sentence_is_replaced_or_dropped_but_the_gate_stays(live):
    size = "We may offer up to $75 million of shares issued under our ATM program."
    past = "Since its start in 2021 we have sold a total of $30 million of shares under the ATM program."
    sold = "In the third quarter we sold 2,478,275 shares under the ATM program at an average price of $80.70 per share."
    shelf = filings(("10-Q", ago(20), ""), ("S-3ASR", ago(300), ""), reportDate=["2026-09-30", ""])
    today = record(shelf, pages(" ".join([size, past, sold])))
    assert today["atm"]["q"] == [ago(20), size, None, "text", "1/000000000126000000/0.htm"]
    wrong = {size: "NOT_SALES", past: "SOLD_OTHER_TIME", sold: "SOLD_THIS_YEAR"}
    asked = []
    for _ in range(3):  # one question at a time: the next sentence matters only when this one is rejected
        rec = record(shelf, unread, today)
        asked += [s for _, s in live(lambda s: wrong[s["sentence"]])]
    assert asked == [{"period_end": "2026-09-30", "sentence": s} for s in (size, past, sold)]
    assert rec["atm"]["q"] == [ago(20), sold, None, "text", "1/000000000126000000/0.htm"]
    none_left = record(shelf, pages(size))
    live(lambda s: pytest.fail("the same sentence was asked twice"))
    assert "q" not in none_left["atm"] and gate(none_left) == gate(today) == {**gate(today), "has_atm": True, "q_sales_pct": None}
    assert seal.atm_reason(none_left["atm"], 1e9) == seal.atm_reason(today["atm"], 1e9)


def test_a_sentence_that_is_no_order_leaves_the_card(live):
    def order(n, more=""):
        return f"On day {n} the Company received a purchase order from Alpha Beta Corp. for {n} million lasers worth ${n} million{more}."
    long = " under a plan that " + "covers many optical modules and " * 7 + "ends soon"
    recent = filings(*[("8-K", ago(n + 1), "8.01") for n in range(3)])
    today = record(recent, pages(order(1), order(2, long), order(3)))
    assert [row[2] for row in today["on"]] == [1e6, 2e6] and today["on"][1][1].endswith("…") and all(len(row) == 5 for row in today["on"])
    assert shown(record(recent, unread, today)) == shown(today)
    asked = live(lambda s: "NOT_ORDER" if "day 2" in s["sentence"] else "ORDER")
    assert [s["sentence"] for _, s in asked] == [order(1), order(2, long)], "the whole sentence is asked, not the cut one"
    assert [row[2] for row in record(recent, unread, today)["on"]] == [1e6, 3e6]
    old = {"pv": 1, "nx": today["nx"], "on": today["on"]}  # a record of v19.4.0 holds only the excerpts
    assert record(recent, unread, old)["on"] == today["on"]
    assert not [s for _, s in live(lambda s: None) if s["sentence"].endswith("…")], "a cut sentence is not judged"


def listing(symbol, market, name, **more):
    return {"symbol": symbol, "market": market, "name": name, "quarter": "2026-09-30", "revenue_ttm_usd": 3e8, "yoy": 0.3, "gross_margin": 0.4,
            "eligible": True, "ready": True, "exit_reason": None, "score": 50.0, "liquidity": {"dv": 1e6}, "flags": [], **more}


def test_one_engine_alone_never_splits_two_listings():
    """A wrong DIFFERENT gives one company two places in the list."""
    kind = cp.s1_kinds()["listing_pair"]
    sure = {"SAME": 0.0, "DIFFERENT": 0.99, "UNCLEAR": 0.01}
    assert cp.s1_verdict(kind, {"reasoner": sure}) == cp.s1_verdict(kind, {"vision_vl": sure}) == ("WAIT", None)
    assert cp.s1_verdict(kind, {"reasoner": sure, "vision_vl": sure}) == ("ACCEPTED", "DIFFERENT")


def test_one_name_in_two_markets_is_no_question(live):
    rows = {r["symbol"]: r for r in (listing("SHEL.L", "UK", "殼牌"), listing("SHELL.AS", "NL", "殼牌"))}
    assert dp._issuer_root("殼牌") == "" and sum(bool(r.get("duplicate_of")) for r in dp.dedupe_listings(rows).values()) == 1
    assert live(lambda s: "DIFFERENT") == []


@pytest.mark.parametrize("label", [None, "SAME", "DIFFERENT"])
def test_two_companies_with_the_same_figures_both_stay(live, label):
    def merged():
        rows = {r["symbol"]: r for r in (listing("134380.KS", "KR", "Miwon Chemicals"), listing("NSNG", "US", "Nsing Technologies"), listing("MIW.DE", "DE", "Miwon Chemicals"))}
        return {s: r.get("duplicate_of") for s, r in dp.dedupe_listings(rows).items()}
    today = merged()
    assert sum(d is not None for d in today.values()) == 2
    asked = live(lambda s: label)
    assert sorted(asked, key=str) == [("listing_pair", {"listing_1": "Miwon Chemicals (134380.KS)", "listing_2": "Nsing Technologies (NSNG, New York)"}),
                                      ("listing_pair", {"listing_1": "Miwon Chemicals (MIW.DE)", "listing_2": "Nsing Technologies (NSNG, New York)"})]
    assert merged() == today if label != "DIFFERENT" else sum(d is not None for d in merged().values()) == 1 and merged()["NSNG"] is None


def test_an_archetype_answer_is_a_label_and_nothing_else(live, monkeypatch):
    inp = type("Inp", (), {"root": ROOT})()
    row = {"symbol": "ICHI.BK", "name": "Ichitan", "industry": "泰國市場標的", "score": 60.0, "gross_margin": 0.3, "yoy": 0.4}
    known = {**row, "symbol": "NVDA", "sic": "3674", "archetype": "HARDWARE_SUPPLY_BOTTLENECK"}
    assert dp._s1_label([dict(row), dict(known)], inp) == [row, known]
    assert live(lambda s: "HARDWARE_SUPPLY_BOTTLENECK") == [("archetype", {"company": "Ichitan", "industry": "泰國市場標的"})]
    labelled, same = dp._s1_label([dict(row), dict(known)], inp)
    assert same == known and labelled == {**row, "archetype": "HARDWARE_SUPPLY_BOTTLENECK", "archetype_basis": "SYSTEM_ONE"}
    assert sa.classify_archetype("ICHI.BK", None, "泰國市場標的")["basis"] == "DEFAULT", "scores keep the rule result"
    assert sa.disambiguate_archetype("X", "3674", "", name="Chip Co")["basis"] == "SIC" and live(lambda s: None) == []
    # the pool writes its own guess into the industry text only beside a known archetype, so a model never gets a guess to repeat
    open_row = {"archetype": None, "industry": "泰國市場標的"}
    gu._aind(open_row, "TH")
    assert open_row["industry"] == "泰國市場標的"


def test_a_model_label_does_not_fill_the_bottleneck_list(tmp_path):
    now = datetime(2026, 12, 23, 12, tzinfo=timezone.utc)
    row = {"name": "x", "industry": "泰國・機械", "score": 60.0, "gross_margin": 0.3, "yoy": 0.4, "archetype": "HARDWARE_SUPPLY_BOTTLENECK"}
    path = tmp_path / "active_pool.json"
    path.write_text(json.dumps({"as_of": "2026-12-22", "numbers_asof": "2026-12-22", "global_top20": [{**row, "symbol": "AAA.BK"}, {**row, "symbol": "BBB.BK", "archetype_basis": "SYSTEM_ONE"}]}), encoding="utf-8")
    text = json.dumps(seal.bottleneck_search_block(tmp_path, now, path=path))
    assert "AAA.BK" in text and "BBB.BK" not in text


def test_no_production_code_asks_a_model_live():
    callers = [p.name for p in (ROOT / "scripts").glob("*.py") if "system_one_decide(" in p.read_text(encoding="utf-8").replace("def system_one_decide(", "")]
    assert callers == []
