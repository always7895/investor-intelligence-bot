"""v19.5.12 global multi-source & semi-annual trailing TTM tests."""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import industry_rotation as ir  # noqa: E402
import nonus_events as ne  # noqa: E402
import revenue_consensus_quarterly as rcq  # noqa: E402


def test_nonus_events_tdnet_hkex_asx_parsers_and_closed_tones():
    td_raw = json.dumps({
        "items": [
            {"Tdnet": {"pubdate": "2026-12-20 15:30:00", "title": "自己株式の取得状況に関するお知らせ", "document_url": "https://www.release.tdnet.info/a.pdf"}},
            {"Tdnet": {"pubdate": "2026-12-19 15:30:00", "title": "業績予想の下方修正に関するお知らせ", "document_url": "https://www.release.tdnet.info/b.pdf"}},
            {"Tdnet": {"pubdate": "2026-12-18 15:30:00", "title": "2027年3月期第2四半期決算短信", "document_url": "https://www.release.tdnet.info/c.pdf"}},
        ]
    }).encode()
    td = ne.tdnet_rows(td_raw)
    assert [r[1] for r in td] == ["+", "-", "0"] and all(r[3] == "TDNET" for r in td)

    hk_raw = json.dumps({
        "result": json.dumps([
            {"DATE_TIME": "22/12/2026 18:00", "TITLE": "Positive Profit Alert", "FILE_LINK": "/listedco/listconews/sehk/2026/1222/a.pdf"},
            {"DATE_TIME": "21/12/2026 09:00", "TITLE": "Profit Warning and Trading Halt", "FILE_LINK": "/listedco/listconews/sehk/2026/1221/b.pdf"},
        ])
    }).encode()
    hk = ne.hkex_rows(hk_raw)
    assert [r[:2] for r in hk] == [["2026-12-22", "+"], ["2026-12-21", "-"]] and all(r[3] == "HKEX" for r in hk)

    asx_raw = json.dumps({
        "data": {"items": [
            {"date": "2026-12-23T01:00:00Z", "headline": "Major Offtake Contract Award", "url": ""},
            {"date": "2026-12-22T01:00:00Z", "headline": "Trading Halt Request", "url": "https://cdn-api.markitdigital.com/b"},
            {"date": "2026-12-21T01:00:00Z", "headline": "Glossary of Low-Loss Cable Terms", "url": "https://bad url with spaces"},
        ]}
    }).encode()
    ax = ne.asx_rows(asx_raw)
    assert [r[:2] for r in ax] == [["2026-12-23", "+"], ["2026-12-22", "-"], ["2026-12-21", "0"]]
    assert all(r[3] == "ASX" and r[4].startswith("https://") and " " not in r[4] for r in ax)

    # HKEX empty result ("null") must return [] instead of TypeError
    assert ne.hkex_rows(json.dumps({"recordCnt": 0, "result": "null"}).encode()) == []
    # TDnet strips yanoshin rd.php redirector only when pointing to release.tdnet.info
    td_rd = ne.tdnet_rows(json.dumps({"items": [
        {"Tdnet": {"pubdate": "2026-12-20", "title": "決算短信", "document_url": "https://webapi.yanoshin.jp/rd.php?https://www.release.tdnet.info/inbs/1.pdf"}},
        {"Tdnet": {"pubdate": "2026-12-19", "title": "決算短信2", "document_url": "https://evil.example.com/a.pdf"}},
    ]}).encode())
    assert td_rd[0][4] == "https://www.release.tdnet.info/inbs/1.pdf" and td_rd[1][4] == "https://www.release.tdnet.info/"


def test_nonus_events_daily_budget_reserves_headroom_for_exchange_lists():
    assert ne.REQUESTS_PER_DAY >= 90 and ne.REQUESTS_PER_DAY - ne.COMPANY_STOP_AT >= 12


def test_fred_macro_csv_parser_and_yoy():
    hy_csv = b"observation_date,BAMLH0A0HYM2\n2026-12-22,2.95\n2026-12-23,.\n2026-12-24,3.12\n2027-01-01,9.99\n"
    rows = ir.parse_fred_csv(hy_csv, as_of=date(2026, 12, 26))
    assert rows[-1] == (date(2026, 12, 24), 3.12)


def test_semi_annual_trailing_ttm_upgrades_nonus_annual_base_and_turnaround(tmp_path):
    (tmp_path / "config").mkdir(parents=True)
    for fn in ("bottleneck-layers-v3.json", "markets-v1.json", "option-adr-map-v1.json"):
        (tmp_path / "config" / fn).write_text((ROOT / "config" / fn).read_text("utf-8"), encoding="utf-8")
    # Real SOI.PA shape: FY ends 2026-03-31, H1 trailing TTM ends 2026-09-30 (no quarterly revenue)
    soi_fund = {
        "annualTotalRevenue": [
            {"asOfDate": "2025-03-31", "reportedValue": {"raw": 890851000.0}, "currencyCode": "EUR"},
            {"asOfDate": "2026-03-31", "reportedValue": {"raw": 592319000.0}, "currencyCode": "EUR"},
        ],
        "trailingOperatingRevenue": [
            {"asOfDate": "2026-09-30", "reportedValue": {"raw": 678273000.0}, "currencyCode": "EUR"},
        ],
        "trailingNetIncome": [
            {"asOfDate": "2026-09-30", "reportedValue": {"raw": -197849000.0}, "currencyCode": "EUR"},
        ],
    }
    turn_fund = {
        "annualTotalRevenue": [{"asOfDate": "2025-12-31", "reportedValue": {"raw": 100e6}, "currencyCode": "EUR"}],
        "annualNetIncome": [{"asOfDate": "2025-12-31", "reportedValue": {"raw": -10e6}, "currencyCode": "EUR"}],
        "trailingTotalRevenue": [{"asOfDate": "2026-06-30", "reportedValue": {"raw": 130e6}, "currencyCode": "EUR"}],
        "trailingNetIncome": [{"asOfDate": "2026-06-30", "reportedValue": {"raw": 12e6}, "currencyCode": "EUR"}],
    }
    now = datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc)
    inps = rcq.build_inputs(
        {"ranks": [], "universe": [{"ticker": "SOI.PA"}, {"ticker": "TURN.PA"}]},
        tmp_path, now, fund={"SOI.PA": soi_fund, "TURN.PA": turn_fund}, index={},
    )
    assert inps["SOI.PA"]["annual"]["end"] == "2026-09-30"
    assert inps["SOI.PA"]["annual"]["revenue"] == 678273000.0
    assert inps["SOI.PA"]["annual"]["prior"] == 592319000.0
    assert inps["SOI.PA"]["loss_making"] is True
    assert inps["TURN.PA"]["annual"]["end"] == "2026-06-30"
    assert not inps["TURN.PA"].get("loss_making")
