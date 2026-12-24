"""Review R2: a short network drop must not publish another SEC Top20, and a PC that was off is no dead source."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import core_primitives as cp
import sec_core_b33 as sec
import source_health as health
import source_silence as silence

NOW = datetime(2026, 12, 24, 8, 20, tzinfo=timezone.utc)


@pytest.mark.parametrize("no_facts,no_filing,reason", [((3,), (), "B33_STRICT_ANNUAL_ACC_QUALIFIED_BELOW_20"), ((), (4,), "B33_STRICT_ANNUAL_ACC_QUALIFIED_BELOW_20"),
                                                       ((3, 5), (), "SEC_COMPANIES_UNREADABLE"), ((3,), (4,), "SEC_COMPANIES_UNREADABLE")])
def test_one_unreadable_company_is_named_and_two_stop_the_list(monkeypatch, capsys, no_facts, no_filing, reason):
    """8 seconds without network left out five companies, the refresh said OK, and the SEC Top20 of the next 8 hours was another one."""
    chosen = [{"ticker": f"T{n}", "cik": n} for n in range(1, 27)]
    run = sec.Run()
    run.mem.update(identity={"selected": chosen}, facts={c["cik"]: (None, {}) if c["cik"] in no_facts else ({"cik": c["cik"]}, {}) for c in chosen},
                   fundamentals={"items": [{**c, "revenue_variants": {}} for c in chosen if c["cik"] not in no_facts]},
                   filings={c["ticker"]: c for c in chosen if c["cik"] not in (*no_facts, *no_filing)})
    monkeypatch.setattr(sec, "choose_bound_pair", lambda *a: (None, {"SEC_HISTORY_PAGE": 0}))
    with pytest.raises(sec.SourceFailure) as e:
        sec.step_company_reports(run)
    assert e.value.reason == reason
    assert (f"STEP unreadable_cik_{(*no_facts, *no_filing)[0]} exit=0" in capsys.readouterr().out) == (reason != "SEC_COMPANIES_UNREADABLE")


def test_days_without_the_pc_are_no_silence_of_the_sources(tmp_path):
    """The seed of the cloud standby carries the memory of the PC: on day 4 the card said the ECB had not answered, though the standby had just read it."""
    state = {"匯率/ecb": ["a", "2026-12-24", "2026-12-24"], "公司名稱/hkex-listed": ["b", "2026-12-24", "2026-12-24"], "公司名稱/old": ["c", "2026-12-19", "2026-12-19"]}
    (tmp_path / "data/cache").mkdir(parents=True)
    cp.atomic_write_json(tmp_path / silence.STATE, state)
    assert health.quiet(tmp_path, NOW + timedelta(5)) == {"公司名稱": ("stale", "12-19 起沒有回應：old", datetime(2026, 12, 19, tzinfo=timezone.utc))}
    (tmp_path / silence.STATE).unlink()
    assert health.quiet(tmp_path, NOW) == {}


def test_an_empty_list_of_a_closed_day_is_an_answer(tmp_path, monkeypatch):
    entry = lambda at, tried, **k: {"status": "FAIL" if k else "OK", "at": cp.utc_iso(at), "tried": cp.utc_iso(tried), **k}
    (tmp_path / "data/cache").mkdir(parents=True)
    closed, traded = [NOW.date() - timedelta(4)], [NOW.date() - timedelta(4), NOW.date() - timedelta(2)]
    for days, reason, when in ((closed, "TW_LIST_EMPTY", NOW), (closed, "HTTP Error 503", NOW - timedelta(4)), (traded, "TW_LIST_EMPTY", NOW - timedelta(4)), ([], "TW_LIST_EMPTY", NOW - timedelta(4))):
        monkeypatch.setattr(health, "_taiwan_days", lambda root: days)
        cp.atomic_write_json(tmp_path / health.nonus_events.OUTPUT, {"sources": {"TWSE": entry(NOW - timedelta(4), NOW, reason=reason), "DART": entry(NOW, NOW)}})
        assert health.notices(tmp_path, NOW) == when.replace(second=0)


def test_the_words_come_before_a_long_feed_name(tmp_path, monkeypatch):
    monkeypatch.setattr(silence, "silent", lambda root, now: {"其他市場股價/price:nasdaq-stockholm-first-north": ("no answer", "2026-12-24")})
    assert health.quiet(tmp_path, NOW)["其他市場股價"][1][:40].startswith("12-24 起沒有回應：price:nasdaq")
