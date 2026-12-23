"""v19.5.0 owner N2: the supply-chain graph and the bottleneck leaders carry their proof, their check date and an expiry (REQ-06)."""
from __future__ import annotations

import json
import random
import sys
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import core_primitives as cp  # noqa: E402
import dynamic_pool as dp  # noqa: E402
import serenity_archetypes as sa  # noqa: E402
import v345_collect as collect  # noqa: E402

GRAPH = json.loads((ROOT / cp.LEAD_GRAPH_REL).read_text("utf-8"))["links"]
LIVE = [ln for ln in GRAPH if ln["status"] != "UNSUPPORTED"]
CHECKED = min(date.fromisoformat(ln["checked"]) for ln in LIVE)
SUFFIXES = {"." + s.lstrip(".") for m in json.loads((ROOT / "config/markets-v1.json").read_text("utf-8"))["markets"] for s in [m["suffix"]]}


def inputs(links=GRAPH):
    inp = object.__new__(dp.Inputs)
    inp._lead_links, inp._lead_graphs = links, {}
    return inp


def weights(links, day=CHECKED):
    return {(ln["upstream"], ln["downstream"], "via" in ln): ln["weight"] for ln in inputs(links)._graph_for(str(day)).links}


def test_every_link_names_its_document_and_check_date():
    pairs = [(ln["upstream"], ln["downstream"]) for ln in GRAPH]
    assert len(set(pairs)) == len(pairs)
    for ln in GRAPH:
        assert ln["status"] in {"CONFIRMED", "CHANGED", "UNSUPPORTED"} and ln["evidence_ref"].strip() and ln["evidence"].strip(), ln
        assert ln["url"].startswith("https://") and " " not in ln["url"], ln
        assert ln["filed"] <= ln["checked"] <= str(date.today()) and ln["verified_asof"] <= ln["checked"], ln
        assert ln["metric_driver"] in {"capex", "revenue"}
    # a rejected row would vanish without a word
    assert sa.SupplyChainLeadGraph(GRAPH).rejected == []


def test_every_node_is_a_listed_symbol_of_a_known_market():
    # undotted nodes are checked against the SEC list in test_v195_A
    nodes = {ln[side] for ln in GRAPH for side in ("upstream", "downstream")}
    assert sorted(n for n in nodes if "." in n and "." + n.rpartition(".")[2] not in SUFFIXES) == []


def test_a_new_link_is_unknown_before_its_document():
    for ln in GRAPH:
        if ln["verified_asof"] > "2025-06-30":
            assert ln["verified_asof"] == ln["filed"], ln
            before = date.fromisoformat(ln["filed"]) - timedelta(1)
            assert (ln["upstream"], ln["downstream"], False) not in weights(GRAPH, before)


def test_no_weight_rises_when_other_links_are_switched_off():
    rng = random.Random(195)
    for _ in range(150):
        off = set(rng.sample(range(len(GRAPH)), rng.randint(1, len(GRAPH))))
        before = weights(GRAPH)
        after = weights([{**ln, "status": "UNSUPPORTED"} if i in off else ln for i, ln in enumerate(GRAPH)])
        assert all(w <= before.get(k, 0.) + 1e-12 for k, w in after.items())
        assert not any((GRAPH[i]["upstream"], GRAPH[i]["downstream"], via) in after for i in off for via in (False, True))


def test_weights_only_fall_with_age_and_end_at_zero():
    rng = random.Random(400)
    links = [{**ln, "checked": str(CHECKED - timedelta(rng.randint(0, 300)))} for ln in GRAPH]
    last = None
    for day in range(0, 900, 5):
        now = weights(links, CHECKED + timedelta(day))
        assert last is None or all(w <= last.get(k, 0.) + 1e-12 for k, w in now.items()), day
        last = now
    assert last == {}
    one = {"checked": "2026-12-24"}
    life = {n: cp.link_life(one, str(date(2026, 12, 24) + timedelta(n))) for n in (-500, 0, 400, 401, 550, 551)}
    assert life == {-500: 1., 0: 1., 400: 1., 401: .5, 550: .5, 551: 0.}
    assert cp.link_life({}, "2026-12-24") == cp.link_life({"checked": "soon"}, "2026-12-24") == 0.


# effective total per customer in v19.4.0 for the customers that got a new link
OLD_TOTAL = {"AMD": 1.5, "AMZN": 1.98, "ANET": .7, "GOOGL": 15 / 7, "META": 2., "MRVL": .7, "MSFT": 2., "2330.TW": 1.98, "005930.KS": .6}


def test_a_new_link_does_not_raise_the_total_of_its_customer():
    now = weights(GRAPH)
    for customer, old in OLD_TOTAL.items():
        assert sum(w for (up, _, via), w in now.items() if up == customer and not via) <= old + 1e-9, customer
    assert {ln["upstream"] for ln in GRAPH if ln["verified_asof"] > "2025-06-30"} == set(OLD_TOTAL)


def test_telemetry_counts_only_proven_links_and_gives_the_oldest_check():
    inp = inputs([*GRAPH[:-1], {**GRAPH[-1], "checked": str(CHECKED - timedelta(90))}])
    inp._fund_signals = lambda day: {}
    got = inp.lead_telemetry(str(CHECKED))
    assert (got["edges"], got["checked"]) == (len(LIVE), str(CHECKED - timedelta(90)))
    assert inp.lead_telemetry(str(CHECKED + timedelta(551))) == {}


def test_expiry_is_announced_60_days_ahead(tmp_path):
    due = CHECKED + timedelta(cp.LINK_HALF_DAYS)
    line = lambda before: [x for x in collect.expiry_lines(ROOT, due - timedelta(before)) if "supply_chain" in x or "leaders" in x]
    assert line(61) == []
    assert line(60) == [f"EXPIRES {due}:d=60:n={len(LIVE)} supply_chain_links", f"EXPIRES {due}:d=60:n=1 bottleneck_leaders"]
    assert line(-10)[0].startswith(f"EXPIRES {due}:d=-10:")
    (tmp_path / "config").mkdir()
    for body in ("{", '{"links": [{}]}', '{"links": [{"checked": "soon"}]}', "[]"):
        (tmp_path / cp.LEAD_GRAPH_REL).write_text(body, "utf-8")
        assert collect.expiry_lines(tmp_path, due) == [f"EXPIRES unreadable {cp.LEAD_GRAPH_REL.name}"], body


def test_bottleneck_catalog_has_a_check_date_and_whole_rows():
    doc = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text("utf-8"))
    assert cp.canonical_day(doc["leaders_checked"])
    for topic in doc["topics"]:
        symbols = [row[0] for row in topic["leaders"]]
        assert len(set(symbols)) == len(symbols) <= 15 and all(len(row) == 3 and all(row) for row in topic["leaders"]), topic["id"]
