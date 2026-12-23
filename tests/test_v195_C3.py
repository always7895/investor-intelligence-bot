"""v19.5.0 REQ-04 / REQ-07: protective put and bull call spread, earnings date on the option documents. No network.

`python tests/test_v195_C3.py` writes tests/fixtures/option-ideas.json again. cloud/test/v195-C3.test.ts sends the same
chains through the Worker and expects the same choices.
"""
import json
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import build_market_quotes_options as options
import option_ideas as ideas
import public_options_provider_gate as gate

FIXTURE = ROOT / "tests/fixtures/option-ideas.json"
RULES = ideas.RULES
PUT, SPREAD = ideas.NAMES
REASONS = {"days", "quote", "delta", "liquid", "cost"}


def row(leg):
    return dict(zip(("strike", "bid", "ask", "oi"), leg), iv=None)


def pick(chain):
    spot, days = chain["spot"], chain["days"]
    calls, puts = (
        gate.calculate_side([row(leg) for leg in chain[key]], spot, days, None, put=key == "puts") for key in ("calls", "puts")
    )
    price = lambda leg, put, buy: options._L(leg, spot, days, e=put, b=buy)
    found = ideas.choose(calls["computed"], puts["computed"], spot, days, chain["currency"], options._filter_liquid, price)
    return found, calls, puts


def random_chain(rng, strikes=14):
    """Black-Scholes prices with spreads, missing sides, crossed quotes and thin open interest."""
    spot, days, vol = round(rng.uniform(15, 700), 2), rng.randint(3, 58), rng.choice([rng.uniform(0.15, 1.1), rng.uniform(1.2, 2.6)])
    move = spot * vol * (max(days, 7) / 365) ** 0.5
    step = next(s for s in (0.5, 1, 2.5, 5, 10, 25, 50, 100, 200) if s >= move / 5)
    spreads = rng.choice([(0.01, 0.08), (0.02, 0.35), (0.1, 0.7)])
    chain = {"spot": spot, "days": days, "currency": rng.choice(["USD", "USD", "SEK"]), "calls": [], "puts": []}
    for key, price, side in (("calls", gate.bs_call_price, 1), ("puts", gate.bs_put_price, -1)):
        first, no_bids = int(spot / step) + (side > 0), rng.random() < 0.05
        for n in range(-1, strikes - 1):
            strike = round((first + side * n) * step, 2)
            if strike <= 0:
                continue
            middle, wide = price(spot, strike, days / 365, vol * rng.uniform(0.97, 1.03)), rng.uniform(*spreads) / 2
            bid, ask = round(middle * (1 - wide), 2), round(middle * (1 + wide) + 0.004, 2)
            fault = rng.random()
            if fault < 0.05:
                bid, ask = ask + 0.02, bid
            elif fault < 0.1 or no_bids:
                bid = None
            chain[key].append([strike, bid, ask, rng.choice([None, 0, 1, 3, 7, 250, 4000])])
    return chain


def one_side_uses_history(calls, puts):
    return "HISTORICAL_VOL" in (calls["basis"], puts["basis"])


def other_choice(chain, target, key, value):
    """The choice after one rule is switched off: shows whether the chain tests that rule at all."""
    with pytest.MonkeyPatch.context() as patch:
        (patch.setitem if isinstance(target, dict) else patch.setattr)(target, key, value)
        return pick(chain)[0]


def fixture():
    """Chains until every result of both strategies is present: 8 times a choice, 2 times each failed rule, and 2 times
    each a chain whose choice depends on the certainty of the delta and on the target delta of the put."""
    rng, chains = random.Random(1950), []
    missing = {(name, result): 8 if result == "ok" else 2 for name in ideas.NAMES for result in REASONS | {"ok"}}
    missing |= {"certain": 2, "target": 2}
    while any(count > 0 for count in missing.values()):
        chain = random_chain(rng, 10)
        want, calls, puts = pick(chain)
        results = [(name, block.get("unavailable", "ok")) for name, block in want.items()]
        if missing["certain"] > 0:
            results += ["certain"] * (other_choice(chain, gate, "DELTA_UNCERTAINTY_TRIGGER", 9) != want)
        if missing["target"] > 0:
            results += ["target"] * (other_choice(chain, RULES[PUT], "target", 0) != want)
        # the live Worker has no 60-day price history, so it cannot price a side whose quotes are all too wide
        if one_side_uses_history(calls, puts) or all(missing[result] <= 0 for result in results):
            continue
        # neither side makes a card out of a chain in which none of the three older strategies fits
        terms = {"prepared_calls": calls["computed"], "prepared_puts": puts["computed"], "x": chain["currency"]}
        rows = [[row(leg) for leg in chain[key]] for key in ("calls", "puts")]
        older = options._d2(*rows, chain["spot"], chain["days"], **terms)
        tiers, _ = options.covered_call_tiers(
            rows[0], chain["spot"], chain["days"], prepared=calls["computed"], currency=chain["currency"]
        )
        if not tiers and all("unavailable" in block for block in older.values()):
            continue
        for result in results:
            missing[result] -= 1
        chains.append({**chain, "want": want})
    return {"chains": chains}


def test_the_stored_chains_give_the_stored_choice():
    chains = json.loads(FIXTURE.read_text("utf-8"))["chains"]
    kinds = {name: {chain["want"][name].get("unavailable", "ok") for chain in chains} for name in ideas.NAMES}
    assert all(kinds[name] == REASONS | {"ok"} for name in ideas.NAMES), kinds
    for chain in chains:
        assert pick(chain)[0] == chain["want"]


def usable(chain, key, band, put, buy):
    """The rules written a second time, without the production helpers for band and liquidity."""
    sek, legs = chain["currency"] == "SEK", []
    side = gate.calculate_side([row(leg) for leg in chain[key]], chain["spot"], chain["days"], None, put=put)
    for leg in side["computed"]:
        if band[0] <= leg["delta_exact"] <= band[1]:
            legs.append((leg, (leg["ask"] - leg["bid"]) / (leg["ask"] + leg["bid"]) * 2))
    for spread, bid, oi in ((0.5, 0.1, 5) if sek else (0.4, 0.05, 5), (0.6, 0.05, 1)):
        good = [leg for leg, wide in legs if wide <= spread and leg["bid"] >= bid and (leg["oi"] is None or leg["oi"] >= oi)]
        if good:
            return [(leg, options._L(leg, chain["spot"], chain["days"], e=put, b=buy)) for leg in good]
    return []


def test_property_the_choice_follows_the_rules_and_the_gate_accepts_only_that():
    rng, chosen = random.Random(1), {PUT: 0, SPREAD: 0}
    for _ in range(600):
        chain = random_chain(rng)
        found, calls, puts = pick(chain)
        spot, days = chain["spot"], chain["days"]
        model = gate.cycle_model_wire(calls, puts, [], [])
        put_rule, spread_rule = RULES[PUT], RULES[SPREAD]
        quotes = {key: {tuple(leg[:3]) for leg in chain[key]} for key in ("calls", "puts")}
        put_fits = [x for x in usable(chain, "puts", put_rule["delta"], True, True) if x[1] <= put_rule["max_cost_of_price"] * spot + 1e-9]
        pair_fits = [
            (b, s)
            for b in usable(chain, "calls", spread_rule["buy_delta"], False, True)
            for s in usable(chain, "calls", spread_rule["sell_delta"], False, False)
            if 0 < b[1] - s[1] <= spread_rule["max_cost_of_width"] * (s[0]["strike"] - b[0]["strike"]) + 1e-9
        ]
        for name, fits in ((PUT, put_fits), (SPREAD, pair_fits)):
            block = found[name]
            assert ("unavailable" in block) == (days < RULES["min_days"] or not fits), (name, chain, block)
            if "unavailable" in block:
                assert block["unavailable"] in REASONS
                continue
            chosen[name] += 1
            assert all(tuple(leg[:3]) in quotes["puts" if name == PUT else "calls"] for leg in block.values())
            ideas.check(name, block, spot, days, model, None)
            for key, leg in block.items():
                strike, bid, ask, limit, delta = leg
                assert 0 < bid <= limit <= ask
                for wrong in (
                    [strike, ask + 0.01, bid, limit, delta],  # crossed
                    [strike, bid, ask, round(ask + 0.01, 2), delta],
                    [2 * spot - strike, bid, ask, limit, delta],  # in the money
                    [strike, bid, ask, limit, round(delta + 0.11, 3)],
                    [strike, bid, ask, limit],
                    [strike, bid, None, limit, delta],
                ):
                    with pytest.raises(gate.MarketProductValidationError):
                        ideas.check(name, {**block, key: wrong}, spot, days, model, None)
        if "put" in found[PUT]:
            best = min(abs(leg["delta_exact"] - put_rule["target"]) for leg, _ in put_fits)
            assert abs(found[PUT]["put"][4] - put_rule["target"]) <= best + 0.0006
        if "buy" in found[SPREAD]:
            miss = lambda bought, sold: abs(bought - spread_rule["buy_target"]) + abs(sold - spread_rule["sell_target"])
            best = min(miss(b["delta_exact"], s["delta_exact"]) for (b, _), (s, _) in pair_fits)
            assert miss(found[SPREAD]["buy"][4], found[SPREAD]["sell"][4]) <= best + 0.0012
    assert min(chosen.values()) > 100, chosen


def test_a_costly_choice_is_refused_by_the_gate():
    chain = next(c for c in json.loads(FIXTURE.read_text("utf-8"))["chains"] if "put" in c["want"][PUT] and "buy" in c["want"][SPREAD])
    _, calls, puts = pick(chain)
    model = gate.cycle_model_wire(calls, puts, [], [])
    for name, key in ((PUT, "max_cost_of_price"), (SPREAD, "max_cost_of_width")):
        ideas.check(name, chain["want"][name], chain["spot"], chain["days"], model, None)
        with pytest.MonkeyPatch.context() as patch:
            patch.setitem(RULES[name], key, 0.001)
            assert pick(chain)[0][name] == {"unavailable": "cost"}
            with pytest.raises(gate.MarketProductValidationError, match="IDEA_COST"):
                ideas.check(name, chain["want"][name], chain["spot"], chain["days"], model, None)


def nasdaq_payload(spot, expiries, now):
    rows = []
    for expiry in expiries:
        days = (expiry - now.date()).days
        rows.append({"expirygroup": f"{expiry:%B %d, %Y}"})
        for strike in range(int(spot * 0.7), int(spot * 1.3), 2):
            row = {"strike": f"{strike}.00", "expirygroup": ""}
            for side, price in (("c", gate.bs_call_price), ("p", gate.bs_put_price)):
                middle = price(spot, strike, days / 365, 0.5)
                row |= {
                    f"{side}_Bid": f"{middle * 0.99:.2f}", f"{side}_Ask": f"{middle * 1.01 + 0.004:.2f}",
                    f"{side}_Last": "--", f"{side}_Volume": "10", f"{side}_Openinterest": "900",
                }
            rows.append(row)
    return {"data": {"lastTrade": f"LAST TRADE: ${spot} (AS OF {now:%b %d, %Y} 12:00 PM ET)", "table": {"rows": rows}}}


def test_the_option_document_carries_the_two_blocks_and_the_earnings_date(monkeypatch, tmp_path):
    import earnings_dates
    import publish_sealed_snapshot as publisher

    monday = datetime(2027, 1, 4, 17, tzinfo=timezone.utc)  # weekly choice 2027-01-08, monthly choice 2027-01-15
    for now, same_contract in ((monday, False), (monday + timedelta(4, 14400), True)):
        weekly = [] if same_contract else [date(2027, 1, 8)]
        monkeypatch.setattr(options, "_M", lambda url: nasdaq_payload(100.0, [*weekly, date(2027, 1, 15)], now))
        cycles = options.nasdaq_us_options("TEST", 100.0, now.date(), options.iso(now))
        monthly = cycles["monthly"]["strategies"]
        assert set(monthly) == {"csp", "collar", PUT, SPREAD}
        assert set(cycles["weekly"]["strategies"]) == (set(monthly) if same_contract else {"csp", "collar"})
        if same_contract:
            assert monthly[PUT] == cycles["weekly"]["strategies"][PUT]
            continue
        assert set(monthly["csp"]) == {"suggestions"} and set(monthly["collar"]) == {"put", "items"}
        monkeypatch.setattr(earnings_dates, "fields", lambda root, at: {"TEST": {"ed": "2027-01-14", "es": 1}, "GONE": {"ed": "2027-01-14", "es": 0}})
        doc = {"generated_at": options.iso(now), "options": {"TEST": cycles, "NONE": {"weekly": {"unavailable": "x"}}}}
        doc = json.loads(json.dumps(doc))
        sealed = publisher.market_options(doc, now)
        assert sealed["TEST"]["_ed"] == ["2027-01-14", 1] and "_ed" not in sealed["NONE"]
        assert sealed["TEST"]["monthly"]["strategies"] == monthly
        # one wrong block costs only that block
        doc["options"]["TEST"]["monthly"]["strategies"][SPREAD]["buy"][3] = 99.0
        kept = publisher.market_options(doc, now)["TEST"]["monthly"]["strategies"]
        assert "unavailable" in kept[SPREAD] and {k: v for k, v in kept.items() if k != SPREAD} == {k: v for k, v in monthly.items() if k != SPREAD}
        # a failing earnings file must not stop the option document
        monkeypatch.setattr(earnings_dates, "fields", lambda root, at: 1 / 0)
        assert "_ed" not in publisher.market_options(doc, now)["TEST"]


def test_the_taifex_document_carries_the_earnings_date(monkeypatch, tmp_path):
    import earnings_dates
    import v342_sec_seal as seal

    monkeypatch.setattr(seal, "worker_lazy_key_ok", lambda *a: True)
    (tmp_path / "config").mkdir()
    (tmp_path / "config/taifex-stock-option-underlyings-v1.json").write_text('{"single_stock_options":{"2330":"CDO","2317":"DHO"}}')
    (tmp_path / "data/cache").mkdir(parents=True)
    rows = [
        {"trade_date": "2026-12-22", "trading_session": "REGULAR", "contract_code": code, "contract_month_week": "202701", "option_type": "call",
         "strike": 1000, "settlement_price": 1.5, "open_interest_contracts": 7, "volume_contracts": 1}
        for code in ("CDO", "DHO")
    ]
    (tmp_path / "data/cache/taifex-options-eod-latest.json").write_text(json.dumps({"items": rows}))
    now = datetime(2026, 12, 23, 1, tzinfo=timezone.utc)
    known = {"2330.TW": {"ed": "2027-01-14", "es": 0}}
    for dates, want in ((lambda root, at: known, ["2027-01-14", 0]), (lambda root, at: 1 / 0, None)):
        monkeypatch.setattr(earnings_dates, "fields", dates)
        symbols = json.loads(seal.taifex_eod_lazy(tmp_path, now)[seal.TAIFEX_KEY])["symbols"]
        assert set(symbols) == {"2330.TW", "2317.TW"} and "ed" not in symbols["2317.TW"]
        assert symbols["2330.TW"].get("ed") == want


if __name__ == "__main__":
    body = json.dumps(fixture(), separators=(",", ":")).replace('{"spot"', '\n{"spot"')
    FIXTURE.write_text(body + "\n", "utf-8", newline="\n")
    print(FIXTURE, len(body))
