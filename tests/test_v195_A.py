"""v19.5.0 owner A: scoring-engine regressions (dropped rules, one-basis acceleration, archetype routing, lead graph)."""
import gzip
import json
import math
import random
import statistics
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import dynamic_pool as dp
import serenity_archetypes as sa

CONFIG = json.loads((ROOT / "config/serenity-industry-archetypes-v1.json").read_text("utf-8"))
KERNELS = CONFIG["precision_v5"]["kernels"]
ONE_SIC = {"HARDWARE_SUPPLY_BOTTLENECK": "3674", "SOFTWARE_CLOUD_NETWORK": "7372", "BIOTECH_PHARMA_MEDTECH": "2834",
           "ENERGY_COMMODITY_CYCLICAL": "1311", "FINANCIAL_EXCHANGE_INFRA": "6200", "CONSUMER_BRAND_PLATFORM": "5399"}


def dropped_inputs():
    receipt = json.loads((ROOT / "config/serenity-r4-receipt-v1.json").read_text("utf-8"))
    rules = json.loads((ROOT / "config/serenity-rules-r4-v1.json").read_text("utf-8"))["rules"]
    return {r["input"] for r in rules if receipt["verdicts"][r["id"]] == "DROPPED"}


def test_no_kernel_row_scores_an_input_whose_rule_was_dropped():
    # Dilution (R05) stays: it is the owner's equity-capture rule, not a growth signal taken from the backtest.
    dropped = dropped_inputs() - {"shares_yoy"}
    assert "gross_margin_change" in dropped
    for archetype, rows in KERNELS.items():
        thresholds = CONFIG["archetypes"][archetype]["thresholds"]
        for key, *_ in rows:
            get = sa._V5_GET.get(key) or (lambda m, th, key=key: sa._f(m, key))
            scored = {name for name in dropped if get({name: .1}, thresholds) is not None}
            assert not scored, (archetype, key, scored)


def test_every_kernel_input_has_a_producer():
    source = "".join((ROOT / "scripts" / f).read_text("utf-8") for f in ("dynamic_pool.py", "global_universe.py", "bottleneck_top20_v3.py"))
    # operating_leverage is filled in by the scorer from the incremental margin.
    raw = {key for rows in KERNELS.values() for key, *_ in rows if key not in sa._V5_GET} - {"operating_leverage"}
    assert raw and [k for k in raw if f"'{k}'" not in source and f'"{k}"' not in source] == []


def test_raw_gross_margin_change_never_moves_the_kernels():
    rng = random.Random(195)
    for _ in range(400):
        prior = rng.uniform(50, 200)
        m = {"revenue_yoy": rng.uniform(-.3, 2), "revenue_yoy_prev": rng.uniform(-.3, 1), "gross_margin": rng.uniform(.05, .9),
             "revenue_prior": prior, "revenue": prior * rng.uniform(.8, 2), "revenue_ttm": 4 * prior}
        if rng.random() < .5:
            m |= {"ebit": rng.uniform(-20, 60), "ebit_prior": rng.uniform(-20, 40)}
        if rng.random() < .5:
            m |= {"gross_profit": rng.uniform(5, 100), "gross_profit_prior": rng.uniform(5, 50)}
        sic = rng.choice(list(ONE_SIC.values()))
        kernels = [sa.precision_score_v5("X", sic, "", m | extra)["kernels"]
                   for extra in ({}, {"gross_margin_change": rng.uniform(.02, .3)}, {"gross_margin_change": -rng.uniform(.02, .3)})]
        assert kernels[0] == kernels[1] == kernels[2], m


def test_top_quintile_spread_on_the_frozen_test_window():
    """4.2pp while the dropped gross-margin rule was scored, 7.3pp without it."""
    quarters = json.loads(gzip.decompress((ROOT / "tests/fixtures/serenity-r4-test-window.json.gz").read_bytes()))["quarters"]
    pct = lambda v: None if v is None else v / 100
    spreads = []
    for rows in quarters.values():
        scored = []
        for outcome, growth, accel, gm_change, rpo, shares in rows:
            m = {"revenue_yoy": pct(growth), "revenue_yoy_prev": None if accel is None else pct(growth - accel),
                 "gross_margin_change": pct(gm_change), "rpo_yoy": pct(rpo), "shares_yoy": pct(shares), "disclosure_regime": "US_SEC"}
            scored.append((sa.precision_score_v5("X", "3674", "", m)["score"], outcome))
        cut = sorted(s for s, _ in scored)[int(len(scored) * .8)]
        spreads.append(statistics.median(o for s, o in scored if s >= cut) - statistics.median(o for s, o in scored if s < cut))
    assert len(spreads) == 7 and min(spreads) > 0 and statistics.fmean(spreads) > 6


def scored_acceleration(m):
    """Invert the growth kernel to the acceleration the engine used."""
    g = CONFIG["precision_v5"]["growth_kernel"]
    squash = lambda x, k: .5 * (1 + (z := math.asinh((x - k["mu"]) / k["tau"])) / math.sqrt(1 + z * z))
    growth = sa.precision_score_v5("X", "3674", "", m)["kernels"]["growth"]
    organic = sa.organic_growth_haircut(m)[0]
    s = (growth - g["rev_yoy"]["w"] * squash(organic, g["rev_yoy"]) - g["margin_lift"]["w"] * .4) / g["rev_accel"]["w"]
    t = 2 * s - 1
    return organic, g["rev_accel"]["mu"] + g["rev_accel"]["tau"] * math.sinh(t / math.sqrt(1 - t * t))


def test_acceleration_uses_one_basis_for_both_quarters():
    rng, deflated = random.Random(196), 0
    for _ in range(500):
        now, prev = rng.uniform(.05, 1.2), rng.uniform(.05, 1.2)
        m = {"revenue_yoy": now, "revenue_yoy_prev": prev, "revenue_ttm": 1000., "goodwill_delta": rng.choice([0., rng.uniform(0, 600)]),
             "total_assets": 2000., "assets_yoy": rng.uniform(0, 1.5), "shares_yoy": rng.uniform(0, .19), "cfo": 100.}
        organic, acc = scored_acceleration(m)
        # The deflator keeps the sign of the reported change and never enlarges it (floor: prior growth counts as at least -25%).
        assert abs(acc) <= abs(now - prev) + 1e-3 and acc * (now - prev) >= -1e-3, (m, acc)
        if organic < now - .01:
            deflated += 1
        else:
            assert acc == pytest.approx(now - prev, abs=2e-2)
    assert deflated > 100


def test_acquirer_with_rising_growth_is_not_scored_as_decelerating():
    """ONTO 2026Q3: reported +35% then +88%, organic +34%. Point-in-time organic growth was -3% one quarter earlier."""
    m = {"revenue_yoy": .878, "revenue_yoy_prev": .353, "revenue_ttm": 1300., "goodwill_delta": 600., "total_assets": 3400.,
         "assets_yoy": .9, "shares_yoy": .02, "cfo": 250.}
    organic, acc = scored_acceleration(m)
    assert organic < .6 and acc > .2


def test_missing_ebitda_falls_back_to_ebit_for_the_leverage_damper():
    base = {"revenue_yoy": .4, "revenue_ttm": 1000., "ebit_ttm": 200., "cfo_ttm": 1., "cash": 10., "interest_expense": 5., "disclosure_regime": "NONUS_IFRS_OR_LOCAL"}
    fragility = lambda debt, **extra: sa.precision_score_v5("X", "3674", "", {**base, "total_debt": debt, **extra})["dampers"]["fragility"]
    assert fragility(610.) == 1.
    assert fragility(1200.) < 1.
    assert fragility(1200.) == fragility(1200., ebitda_ttm=200.)


GRAPH = json.loads((ROOT / "config/supply-chain-lead-graph-v1.json").read_text("utf-8"))["links"]
# SEC company list as the universe stores it on 2026-12-22: one ticker per CIK. A new undotted node needs its row here.
SEC_TICKERS = {"AAOI": 1158114, "AEHR": 1040470, "ALAB": 1736297, "AMAT": 6951, "AMD": 2488, "AMZN": 1018724, "ANET": 1596532,
               "ASML": 937966, "AVGO": 1730168, "CLS": 1030894, "COHR": 820318, "CRDO": 1807794, "ETN": 1551182, "FN": 1408710,
               "FORM": 1039399, "GEV": 1996810, "GOOG": 1652044, "KLAC": 319201, "LITE": 1633978, "LRCX": 707549, "META": 1326801,
               "MRVL": 1835632, "MSFT": 789019, "MU": 723125, "NVDA": 1045810, "ORCL": 1341439, "TSEM": 928876, "VRT": 1674101}


def inputs_with(tickers):
    inp = object.__new__(dp.Inputs)
    inp.records = {f"{cik:010d}": {"t": t} for t, cik in tickers.items()}
    return inp


def test_every_lead_graph_node_resolves_to_a_line_the_pool_holds():
    nodes = {str(link[side]).upper() for link in GRAPH for side in ("upstream", "downstream")}
    known = inputs_with(SEC_TICKERS).by_ticker()
    assert sorted(n for n in nodes if "." not in n and n not in known) == []
    # A 1:1 ADR is the line the cross-listing filter keeps, so an edge on the home line would be lost.
    listings = json.loads((ROOT / "config/option-adr-map-v1.json").read_text("utf-8"))["listings"]
    assert sorted(n for n in nodes if listings.get(n, {}).get("ratio") == 1) == []


@pytest.mark.parametrize("held", ["GOOG", "GOOGL"])
def test_either_alphabet_class_finds_the_filer(held):
    known = inputs_with({held: 1652044, "MU": 723125}).by_ticker()
    assert known == {"GOOG": 1652044, "GOOGL": 1652044, "MU": 723125}


@pytest.mark.parametrize("sic,text,archetype", [
    (None, "電力與燃氣 Electric Power and Gas", "ENERGY_COMMODITY_CYCLICAL"),
    (None, "Utilities 公用電網與能源基建", "ENERGY_COMMODITY_CYCLICAL"),
    (None, "기계장비 및 관련 물품 도매업", "CONSUMER_BRAND_PLATFORM"),
    (None, "특수 목적용 기계 제조업", "HARDWARE_SUPPLY_BOTTLENECK"),
    (None, "일반 목적용 기계 제조업", "HARDWARE_SUPPLY_BOTTLENECK"),
    (None, "Telecommunications", "SOFTWARE_CLOUD_NETWORK"),
    ("2833", "", "CONSUMER_BRAND_PLATFORM"),
    ("2834", "", "BIOTECH_PHARMA_MEDTECH"),
    ("2836", "", "BIOTECH_PHARMA_MEDTECH"),
    ("2840", "", "CONSUMER_BRAND_PLATFORM"),
    ("2842", "", "CONSUMER_BRAND_PLATFORM"),
    ("2821", "", "ENERGY_COMMODITY_CYCLICAL"),
])
def test_sector_labels_route_to_the_right_archetype(sic, text, archetype):
    got = sa.classify_archetype("X", sic, text)
    assert (got["archetype"], got["basis"] != "DEFAULT") == (archetype, True)


def test_gross_margin_alone_is_not_evidence_of_software():
    for gm in range(0, 100):
        assert sa.classify_archetype("X", None, "", {"gross_margin": gm / 100})["basis"] == "DEFAULT"
