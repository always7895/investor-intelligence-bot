"""Owner FR2: findings of the second review. A source that fails must be seen and must keep what is stored. No network."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import build_identity_shards as identity
import company_news
import company_profile as profile
import earnings_dates as ed
import nonus_events
import source_health as health
import v345_collect as vc

NOW = datetime(2026, 12, 24, 9, tzinfo=timezone.utc)
PAGE = b"<html><body>Just a moment...</body></html>"


def write(root, relative, doc):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, ensure_ascii=False), "utf-8")


def log_lines(root):
    path = root / "data/v342-publication/run.log"
    return [line.split("\t")[1:] for line in path.read_text("utf-8").splitlines()] if path.exists() else []


# ---- dividend yield

def test_a_yield_needs_one_currency_for_dividend_and_price(tmp_path):
    # Yahoo, 2026-12-23: 2.40 CAD / 67.87 USD, 28 TWD / 346.93 USD
    rows = (("SU", .0354, "USD", "CAD"), ("TSM", .0807, "USD", "TWD"), ("SU.TO", .0247, "CAD", "CAD"), ("NONE", .02, None, None))
    quotes = [{"symbol": s, "trailingAnnualDividendYield": y, "currency": c, "financialCurrency": f} for s, y, c, f in rows]
    assert ed.update_yields({"SU": [2.5, "2026-12-23", "USD"]}, quotes, NOW) == {"SU.TO": [2.47, "2026-12-24", "CAD"]}
    assert {"currency", "financialCurrency"} <= set(ed.FIELDS.split(","))
    # rows stored before the check have no currency
    write(tmp_path, ed.OUTPUT, {"dividends": {"SU": [3.54, "2026-12-23"], "MU": [.07, "2026-12-23", "USD"]}})
    assert ed.dividend_yields(tmp_path, NOW) == {"MU": .07}


@pytest.mark.parametrize("answer", [[], [{"symbol": "OTHER"}], [{}], ["x"]])
def test_an_earnings_answer_about_none_of_the_names_is_a_failure(tmp_path, answer):
    write(tmp_path, "data/cache/active_pool.json", {"members": [{"symbol": f"A{i}"} for i in range(250)]})
    stamp = int(datetime(2027, 2, 1, 21, tzinfo=timezone.utc).timestamp())
    good = lambda batch: [{"symbol": s, "earningsTimestampStart": stamp, "earningsTimestampEnd": stamp} for s in batch]
    assert ed.run(tmp_path, NOW, good) == "OK"
    later = NOW + timedelta(days=1)
    assert ed.run(tmp_path, later, lambda batch: good(batch) if "A0" in batch else answer) == "FAILED:EMPTY"
    saved = json.loads((tmp_path / ed.OUTPUT).read_text("utf-8"))
    assert saved["generated_at"] == "2026-12-24T09:00:00Z" and len(saved["rows"]) == 250


# ---- Chinese names

def test_a_name_file_with_the_old_keys_is_refreshed_at_once(tmp_path):
    asked = []

    def runner(command, cwd, timeout, env):
        asked.append(command)
        write(tmp_path, "data/cache/zh_names_latest.json", {"names": {"PA:AIR": ["空中巴士", "WIKI"]}})
        return 0

    for names, status in (({"EUROPE:AIR": ["空中巴士", "WIKI"]}, "OK"), ({"PA:AIR": ["空中巴士", "WIKI"]}, "SKIPPED_FRESH")):
        vc.write_stamped_cache(tmp_path, "zh_names", {"names": names}, now=NOW - timedelta(hours=1), max_age_hours=120)
        assert vc._k2(tmp_path, NOW, runner=runner)["status"] == status
    assert len(asked) == 1 and vc._k2(tmp_path, NOW, runner=runner)["status"] == "SKIPPED_FRESH"


@pytest.mark.parametrize("label,listed,same", [
    ("Silicon Graphics International", "Somnigroup International Inc. Common Stock", False),
    ("TECO Energy", "T1 Energy Inc. Common Stock", False),
    ("Knoll", "MillerKnoll, Inc. - Common Stock", False),
    ("American International Group", "American International Group, Inc. New Common Stock", True),
    ("American Financial Group", "American Financial Group, Inc. Common Stock", True),
    ("Capital One", "Capital One Financial Corporation Common Stock", True),
    ("Micron Technology", "Micron Technology, Inc. - Common Stock", True),
])
def test_a_common_word_does_not_make_two_companies_one(label, listed, same):
    assert identity.same_company(label, listed) is same


# ---- failures that nobody saw

def announcements(day="1151224"):
    return json.dumps([{"公司代號": "2330", "發言日期": day, "發言時間": "90000", "主旨": "公告本公司取得訂單", "符合條款": "第51款"}]).encode()


def test_one_dead_announcement_source_is_seen_although_the_file_stays_new(tmp_path, monkeypatch):
    monkeypatch.setattr(nonus_events, "admitted", lambda *a: {"TWSE", "TPEx", "DART", "AFM"})
    write(tmp_path, "data/cache/active_pool.json", {})
    dead, lines = set(), []

    def fetch(url, **_):
        return b"[]" if "tpex" in url and dead else announcements(f"115{when:%m%d}")

    for hour in range(0, 31):
        when = NOW + timedelta(hours=hour)
        if hour == 6:
            dead.add("TPEx")
        status, _, why = nonus_events.run(tmp_path, when, fetch, sleep=lambda _: None).partition(":")
        if not status.startswith(("OK", "SKIPPED_FRESH")):
            assert (status, why) == ("FAILED", "TPEx")
            lines.append((when, status, why))
    check = next(c for c in health.CHECKS if c.logs == ("nonus_events",))
    assert health.notices(tmp_path, when) == NOW and len(nonus_events.load(tmp_path)["rows"]) == 2
    assert health._judge(check, tmp_path, when, {"nonus_events": lines})[0] == "fail"
    assert health._judge(check, tmp_path, NOW + timedelta(hours=49), {})[0] == "stale"
    write(tmp_path, nonus_events.OUTPUT, {"sources": {"DART": {"status": "FAIL"}}})
    assert health._judge(check, tmp_path, NOW, {})[::2] == ("fail", "從未成功")


def test_a_crash_after_the_collectors_and_a_broken_step_leave_a_line(tmp_path, monkeypatch):
    write(tmp_path, "scripts/v345_collect.py", "")
    monkeypatch.setattr(vc, "run_all", lambda *a, **k: {"results": [], "failed": 0})
    monkeypatch.setattr(vc, "refresh_dynamic_pool", lambda *a, **k: "OK")
    monkeypatch.setattr(vc, "stale_lines", lambda *a: [])
    monkeypatch.setattr(vc, "drain_system_one", lambda *a: None)
    broken = lambda *a, **k: 1 / 0
    for name in ("nonus_events.run", "v345_collect.heal_stale_caches", "retention.run"):
        monkeypatch.setattr(name, broken)
    steps = [("consensus", 0, lambda: "OK"), ("backup", 0, broken)]
    monkeypatch.setattr(vc, "last_steps", lambda *a: steps)
    assert vc.main(["--runtime-root", str(tmp_path)]) == 0
    lines = log_lines(tmp_path)
    assert all([phase, "FAILED", ""] in lines for phase in ("backup", "retention"))
    assert [x[1:] for x in lines if x[0] == "collector"] == [["FAILED", "nonus_events"], ["FAILED", "self_heal"]]
    monkeypatch.setattr(vc, "last_steps", broken)
    with pytest.raises(ZeroDivisionError):
        vc.main(["--runtime-root", str(tmp_path)])
    assert log_lines(tmp_path)[-1] == ["offslot", "CRASHED", "ZeroDivisionError"]


def test_a_failed_part_of_the_self_heal_and_of_the_price_job_is_named(tmp_path, monkeypatch):
    monkeypatch.setattr(vc, "rights_gate", lambda *a: [])
    monkeypatch.setattr(vc, "sync_price_shards_to_pit", lambda *a, **k: 1 / 0)
    monkeypatch.setattr("global_free_sources.fetch_taiwan_full_market", lambda *a: {"2330": 1})
    for result, shown in (({"status": "OK", "rows": 5, "errors": {"twse-day-all": "HTTPError"}}, "FAILED:{'twse-day-all': 'HTTPError'}"), ({"status": "OK", "rows": 5}, 5)):
        monkeypatch.setattr(vc, "sync_tw_official_daily_prices", lambda *a, **k: result)
        healed = vc.heal_stale_caches(tmp_path, NOW, runner=lambda *a: 0)
        assert healed["shards_to_pit"] == "FAILED:ZeroDivisionError" and healed["tw_prices"] == shown
    prices = lambda **k: {"generated_at": "2026-12-24T09:00:00Z", "fx": {"rates": {}}, "symbols": {}, "summary": {"quoted": 1, "no_quote": 0}}
    assert vc.collect_prices_fx_job(tmp_path, NOW, force=True, collect=prices)["status"] == "OK"
    monkeypatch.setattr("build_price_shards.sync_fx_to_pit_store", lambda *a, **k: (_ for _ in ()).throw(OSError("disk")))
    result = vc.collect_prices_fx_job(tmp_path, NOW, force=True, collect=prices)
    assert (result["status"], result["error"]) == ("FAILED", "OSError")


# ---- HTTP 200 with the wrong document

@pytest.mark.parametrize("page", [PAGE.decode(), "<urlset/>", "<Error><Code>AccessDenied</Code></Error>"])
def test_a_page_that_is_not_a_feed_is_a_failure(page):
    from collections import Counter

    with pytest.raises(ValueError, match="RADAR_NOT_A_FEED"):
        company_news.parse(page)
    with pytest.raises(ValueError, match="RADAR_NOT_A_FEED"):
        vc._m9(page, "sec_8k", ("Filer",), NOW, Counter())
    rdf = '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"/>'
    for empty in ("<rss/>", '<feed xmlns="http://www.w3.org/2005/Atom"/>', rdf):
        assert company_news.parse(empty) == []


def submissions(cik, accession):
    recent = {"form": ["10-K"], "accessionNumber": [accession], "primaryDocument": ["a.htm"], "filingDate": ["2026-02-20"], "reportDate": ["2025-12-31"]}
    return json.dumps({"cik": cik, "filings": {"recent": recent}}).encode()


REPORT = b'<xbrli:context id="c"><xbrli:startDate>2025-01-01</xbrli:startDate><xbrli:endDate>2025-12-31</xbrli:endDate></xbrli:context>'


def sec(answer, page=REPORT):
    """A SEC site that gives `answer` for the filing list and `page` for the document."""
    index = b'{"directory":{"item":[{"name":"a.htm","size":"1"}]}}'
    return lambda url: answer if "CIK" in url else index if url.endswith("index.json") else page


@pytest.mark.parametrize("answer", [b"{}", b"", b'{"cik":"0000000001"}', submissions(2, "0000000002-26-000001"), PAGE])
def test_a_wrong_sec_answer_keeps_the_stored_report(tmp_path, answer):
    first = profile.refresh_filings(tmp_path, {"MU": 1}, NOW, sec(submissions(1, "0000000001-26-000001")), 60)["MU"]
    assert first["accn"] == "0000000001-26-000001" and "error" not in first
    later = NOW + timedelta(days=8)
    row = profile.refresh_filings(tmp_path, {"MU": 1}, later, sec(answer), 60)["MU"]
    assert row["accn"] == first["accn"] and row["error"] and profile.refused(tmp_path)
    # the same ticker now belongs to another company: nothing of the old one may stay
    row = profile.refresh_filings(tmp_path, {"MU": 9}, later, sec(answer), 60)["MU"]
    assert row["cik"] == 9 and row["error"] and "accn" not in row


@pytest.mark.parametrize("page", [PAGE, b" "])
def test_a_notice_page_is_not_kept_as_an_annual_report(tmp_path, page):
    row = profile.refresh_filings(tmp_path, {"MU": 1}, NOW, sec(submissions(1, "0000000001-26-000001"), page), 60)["MU"]
    assert row["error"] and "accn" not in row and profile.stored(tmp_path, "0000000001-26-000001") is None


# ---- annual reports

def test_a_split_that_is_exactly_the_total_beats_a_longer_one_with_a_subtotal():
    # TGTX 10-K FY2025: 9.359 = 0.152 + 5.615 + 3.592
    items = [("Product", 607.0), ("License, milestone, royalty and other", 9.359), ("License", .152), ("Royalty", 5.615), ("Other", 3.592)]
    assert [n for n, _ in profile._runs(items, 616.359)] == ["Product", "License", "Royalty", "Other"]
    # no exact split: the longest one within the tolerance, as before
    assert len(profile._runs([("A", 50.0), ("B", 30.0), ("C", 19.0)], 100.0)) == 3


def test_an_annual_report_older_than_18_months_is_not_used(tmp_path):
    today, row = NOW.date(), {"cik": 1, "accn": "0000000001-24-000001", "form": "10-K", "doc": "a.htm"}
    for days, reason in ((profile.STALE_DAYS + 1, profile.R_OLD), (profile.STALE_DAYS, profile.R_NO_TOTAL)):
        end = (today - timedelta(days=days)).isoformat()
        filing = {"v": profile.PARSER, "end": end, "fy": 2025, "years": ["2025"], "revenue": [], "names": {}, "capex": [], "customers": []}
        write(tmp_path, f"{profile.STORE}/{row['accn']}.json", filing)
        assert profile.filing_fields(tmp_path, row, today)[0]["prR"] == reason
