"""A publication that cannot happen now is made up by itself in the first hour that works, and run.log names the reason."""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import ranking_write_policy as policy
import revenue_consensus_quarterly as estimates
import sec_core_b33 as sec
import sync_sealed_snapshot_kv as sync
import v342_cadence as cadence
import v342_cycle as cycle
import v342_put_ledger as ledger
import v342_sec_seal as seal
import v345_collect as collect

DAY = datetime(2026, 11, 10, tzinfo=timezone.utc)  # never today: the retry marker is judged by its file time on the same day
# wrangler 4.123 prints this whether the renewal of the sign-in was refused, had no network or met a 503 of the login host
SIGN_IN = ("\x1b[31mX \x1b[41;31m[\x1b[41;97mERROR\x1b[41;31m]\x1b[0m \x1b[1mIn a non-interactive environment, it's necessary to set a "
           "CLOUDFLARE_API_TOKEN environment variable for wrangler to work. Please go to https://developers.cloudflare.com/x for instructions.\x1b[0m")
at = lambda hours: DAY + timedelta(hours=hours)
run_id = lambda t: f"{t:%Y%m%dT%H%M%SZ}-0123456789ab"


class World:
    """Hourly cycle() calls on a faked clock. A publication reaches the faked KV only while broken(now) is false; the ranking never changes."""

    def __init__(self, tmp_path, monkeypatch, broken=lambda t: False, last=-7):
        self.root, self.published, self.log, self.pauses = tmp_path / "V213Runtime", [at(last)] if last is not None else [], [], []
        (self.root / cycle._CFG).parent.mkdir(parents=True)
        (self.root / cycle._CFG).write_text("x=1")
        ledger.init(ledger.ledger_path(self.root), at(-24))
        ledger.enable(self.root, at(-24))
        answer = lambda code, status: (sync.LAST_CALL.update(error_category=code), sync.LAST_CALL_DETAIL.update(http_status=status))

        def cli(args, attempts=None):
            down = broken(self.now)
            answer("TRANSIENT_HTTP" if down else "NONE", 503 if down else None)
            return subprocess.CompletedProcess(args, int(down), json.dumps([{"name": f"snapshot:{run_id(t)}:k"} for t in self.published]))

        def get(key):
            down = broken(self.now)
            answer("TRANSIENT_HTTP" if down else "NONE", 503 if down else None if self.published else 404)
            return json.dumps({"run_id": run_id(self.published[-1])}) if self.published and not down else None

        def publish(root, now):
            cycle._req(not broken(now), "V342_SYNC_READBACK_NOT_CONFIRMED")
            ranking = lambda t: {"generated_at": t.isoformat(), "top": [f"S{i}" for i in range(20)]}
            if not self.published or policy.publication_due(ranking(self.published[-1]), ranking(now), now) != "NO_CHANGE":
                self.published.append(now)
            return {"status": "OK"}

        for owner, name, value in ((cycle, "runtime_root", lambda r: self.root), (cycle, "config", lambda r: {}), (cycle, "_publish", publish),
                                   (cycle, "_snapshot_age", lambda r, now: (now - self.published[-1]) / timedelta(hours=1) if self.published else float("inf")),
                                   (sync, "_run_with_retry", cli), (sync, "client_get", get), (cycle.time, "sleep", self.pauses.append),
                                   (cadence, "append_run_log", lambda root, *row: self.log.append(row))):
            monkeypatch.setattr(owner, name, value)

    def play(self, first, last):
        """One call at every full hour of [first, last); returns the publications in it."""
        for hour in range(first, last):
            self.now = at(hour)
            try:
                cycle.cycle(self.root, now=self.now)
            except cycle.CycleDenied as e:
                self.log.append(("cycle", "FAILED", str(e)))
        return [(t - DAY) / timedelta(hours=1) for t in self.published if t >= at(first)]


@pytest.mark.parametrize("start,end,first", [(8.5, 11.5, 12), (8.5, 9.5, 10), (0.5, 15.5, 16), (16.5, 23.5, 24), (16.5, 40.5, 41)])
def test_an_outage_costs_no_slot(tmp_path, monkeypatch, start, end, first):
    """Cloudflare, the network or the sign-in is away over a slot: the first hour that works publishes. The slot and its only retry used to be spent."""
    world = World(tmp_path, monkeypatch, lambda t: at(start) <= t < at(end))
    done = world.play(0, 48)
    assert min(t for t in done if t >= end) == first, done
    assert ("cycle", "FAILED", "V342_KV_TRANSIENT_HTTP") in world.log


def test_a_short_outage_does_not_even_cost_the_hour(tmp_path, monkeypatch):
    failures = iter([True])
    world = World(tmp_path, monkeypatch, lambda t: next(failures, False))
    assert world.play(9, 10) == [9] and world.pauses == [300]


def test_an_empty_kv_is_no_outage(tmp_path, monkeypatch):
    assert World(tmp_path, monkeypatch, last=None).play(9, 10) == [9]


def test_a_late_publication_never_makes_the_next_slot_skip(tmp_path, monkeypatch):
    """The PC is switched on at any hour of the day and nothing in the ranking changes: no snapshot gets older than the 9 h after which the bot calls it old."""
    for hour in range(24):
        (home := tmp_path / str(hour)).mkdir()
        done = World(home, monkeypatch, last=-40).play(hour, 72)
        assert done[0] == hour or hour == 0, (hour, done)
        assert max(b - a for a, b in zip(done, done[1:])) <= 9, (hour, done)


def test_a_sign_in_that_cannot_be_renewed_is_named_and_tried_again(tmp_path, monkeypatch):
    real = sync._run_with_retry
    world = World(tmp_path, monkeypatch)
    answers = []
    monkeypatch.setattr(sync, "_run_with_retry", real)
    monkeypatch.setattr(sync, "_run_cli", lambda args: subprocess.CompletedProcess(args, *(answers.pop(0) if answers else (1, "", SIGN_IN))))
    assert sync.classify_cli_error("", SIGN_IN) == "AUTHENTICATION_ERROR"
    assert world.play(9, 11) == [] and world.log == [("cycle", "FAILED", "V342_KV_AUTHENTICATION_ERROR")] * 2
    answers += [(1, "", SIGN_IN), (0, "[]", "")]  # a short network failure during the renewal looks the same: it must not cost the hour
    world.pauses.clear()
    assert world.play(11, 12) == [11] and world.pauses == [sync.AUTH_RETRY_SECONDS]


def test_a_failed_sync_leaves_its_reason_in_the_log(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch)
    outcome = {"status": "RETAINED_LAST_GOOD", "phase": "COMPLETE", "retention_reason": "DAILY_KV_LIMIT", "error_category": "DAILY_KV_LIMIT"}
    monkeypatch.setattr(sync, "main", lambda: Path(sys.argv[-1]).write_text(json.dumps(outcome)) * 0)
    with pytest.raises(cycle.CycleDenied, match="V342_SYNC_READBACK_NOT_CONFIRMED"):
        cycle.actual_sync(world.root, tmp_path)
    assert world.log == [("sync", "COMPLETE", "DAILY_KV_LIMIT")]


def test_foreign_figures_live_as_long_as_the_pool(tmp_path, monkeypatch):
    """The cloud standby seals from a seed of up to 14 days. After 4 days every non-US figure had vanished, and it refused to publish so poor a snapshot."""
    asked, load = [], collect.load_fresh_cache
    monkeypatch.setattr(seal, "SCRATCH", tmp_path)
    monkeypatch.setattr(collect, "load_fresh_cache", lambda root, name, now, **k: (asked.append((name, k.get("max_age_hours"))), load(root, name, now, **k))[1])
    collect.write_stamped_cache(tmp_path, "nonsec_fundamentals", {"symbols": {"6857.T": {"x": 1}}, "tw": {"2330.TW": {"x": 1}}}, now=DAY)
    for days, there in ((3, True), (13, True), (15, False)):
        got = seal._nonsec_payload(at(24 * days)), seal._nonsec_subset(at(24 * days), ["6857.T"])
        assert [bool(part) for one in got for part in one[:2]] == [there] * 4, days
    asked.clear()
    monkeypatch.setattr(estimates.cp, "layers_doc", lambda root: {"layers": []})
    estimates.build_inputs({"universe": [], "ranks": []}, tmp_path, at(24), {}, {}, index={})
    assert dict(asked)["nonsec_fundamentals"] == 336


def test_only_the_sec_can_stop_the_sec_refresh(monkeypatch):
    """A required step also asked nasdaqtrader.com, though nobody read the answer: an outage there would have stopped every publication, here and in the cloud."""
    names = dict.fromkeys(c["symbol"] for layer in sec.original_layers() for c in layer["capturers"])
    mapping = {t: {"ticker": t, "cik": n, "exchange": "Nasdaq", "name": t} for n, t in enumerate(names, 1)}

    def down(url, **k):
        raise sec.SourceFailure("PUBLIC_NETWORK_UNAVAILABLE")

    for name, value in (("raw_sec_mapping", lambda: (mapping, {"sha256": "0" * 64})), ("source_get", down), ("store_json", lambda *a: None)):
        monkeypatch.setattr(sec, name, value)
    assert sec.step_identity_shards(sec.Run())["status"] == "OK"
    assert all(host.endswith("sec.gov") for host in sec.ALLOWED_HOSTS)


def test_one_broken_company_does_not_stop_the_publication(monkeypatch):
    """The refresh reads two SEC files for each of 28 companies. An error in one of them ended it, so nothing was published until the SEC repaired that file."""
    broken, items = {3, 4}, [{"ticker": f"T{n}", "cik": n} for n in range(1, 25)]

    def answer(cik, value):
        if cik in broken:
            raise sec.SourceFailure("PUBLIC_HTTP_ERROR")
        return value

    monkeypatch.setattr(sec, "_filing", lambda d: answer(d["cik"], d))
    monkeypatch.setattr(sec, "_facts", lambda cik: answer(cik, ({"cik": cik}, {})))
    monkeypatch.setattr(sec, "from_sec_json", lambda *a, **k: answer(3, None))
    run = sec.Run()
    run.mem["fundamentals"] = {"items": items}
    assert set(sec._filings(run)) == {d["ticker"] for d in items} - {"T3", "T4"}
    assert {cik for cik, (facts, _) in run.facts(d["cik"] for d in items).items() if facts is None} == broken
    page = {"cik": 1, "recent": [], "history": [{"name": "x", "filingFrom": "2019-01-01", "filingTo": "2021-01-01"}]}
    assert sec.bind_fact_to_submissions({"cik": 1, "accession": "a", "filed": "2020-01-01"}, page, {})[0] is False
    broken.update(range(5, 8))  # 19 are left
    with pytest.raises(sec.SourceFailure) as e:
        sec._filings(run)
    assert e.value.reason == "SEC_SUBMISSIONS_REQUIRED_COVERAGE_LOW"
