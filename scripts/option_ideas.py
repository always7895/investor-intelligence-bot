#!/usr/bin/env python3
"""Two buy strategies with a limited loss on the monthly contract: protective put and bull call spread.

The numbers are in config/option-ideas-v1.json. cloud/src/v213/option-ideas.ts applies the same steps in the same
order to a live chain and computes cost, loss, gain and break-even from the legs sealed here.
"""
from pathlib import Path

import core_primitives as cp
import public_options_provider_gate as gate

RULES = cp.rjson(Path(__file__).resolve().parents[1] / "config/option-ideas-v1.json")
NAMES = gate._a6[3:]  # protective_put, bull_call_spread


def _legs(rows, band, currency, liquid):
    """Legs inside the delta band that pass the liquidity rule, or the name of the rule that stopped them."""
    if not rows:
        return "quote"
    inside = [r for r in rows if band[0] <= r["delta_exact"] <= band[1]]
    return liquid(inside, currency) or "liquid" if inside else "delta"


def _put(puts, spot, currency, liquid, price):
    rule = RULES[NAMES[0]]
    legs = _legs(puts, rule["delta"], currency, liquid)
    if isinstance(legs, str):
        return {"unavailable": legs}
    fits = [r for r in legs if price(r, True, True) <= rule["max_cost_of_price"] * spot + 1e-9]
    if not fits:
        return {"unavailable": "cost"}
    return {"put": _wire(min(fits, key=lambda r: (abs(r["delta_exact"] - rule["target"]), r["strike"])), price, True, True)}


def _spread(calls, currency, liquid, price):
    rule = RULES[NAMES[1]]
    buys, sells = (_legs(calls, rule[k], currency, liquid) for k in ("buy_delta", "sell_delta"))
    for legs in (buys, sells):
        if isinstance(legs, str):
            return {"unavailable": legs}
    best = min(
        (
            (abs(b["delta_exact"] - rule["buy_target"]) + abs(s["delta_exact"] - rule["sell_target"]), b["strike"], s["strike"], b, s)
            for b in buys
            for s in sells
            if b["strike"] < s["strike"]
            and 0 < price(b, False, True) - price(s, False, False) <= rule["max_cost_of_width"] * (s["strike"] - b["strike"]) + 1e-9
        ),
        key=lambda x: x[:3],
        default=None,
    )
    return {"buy": _wire(best[3], price, False, True), "sell": _wire(best[4], price, False, False)} if best else {"unavailable": "cost"}


def _wire(row, price, put, buy):
    return [row["strike"], row["bid"], row["ask"], price(row, put, buy), row["delta"]]


def choose(calls, puts, spot, days, currency, liquid, price):
    """calls and puts: rows of gate.calculate_side. liquid(rows, currency) and price(row, put, buy): the rules of the
    other strategies. A leg is [strike, bid, ask, limit, delta]; no idea = {"unavailable": the rule that failed}."""
    if days < RULES["min_days"]:
        return {name: {"unavailable": "days"} for name in NAMES}
    return {NAMES[0]: _put(puts, spot, currency, liquid, price), NAMES[1]: _spread(calls, currency, liquid, price)}


def check(name, block, spot, days, model, history):
    """Raise MarketProductValidationError unless every leg can be derived again from its own quote."""
    rule, sides = RULES[name], gate._b4(model)
    legs = (
        [("put", rule["delta"], True, True)]
        if name == NAMES[0]
        else [("buy", rule["buy_delta"], False, True), ("sell", rule["sell_delta"], False, False)]
    )
    gate._req(set(block) == {leg[0] for leg in legs} and days >= RULES["min_days"], "IDEA_SHAPE")
    checked = []
    for key, band, put, buy in legs:
        gate._req(isinstance(block[key], list) and len(block[key]) == 5, "IDEA_LEG_SHAPE")
        old_volatility = sides["puts" if put else "calls"][0] == "HISTORICAL_VOL"
        row = dict(zip(("strike", "bid", "ask", "limit_price", "delta"), block[key]))
        row["delta_basis"] = "HISTORICAL_VOL" if old_volatility else "QUOTED_IV"
        checked.append(gate._c0(row, j=buy, h=spot, k=put, d=band, b="IDEA", n=days, g=model, f=history))
        if not old_volatility:  # the delta may come from the source, but must fit the bid and ask of the leg
            years = max(days, 1) / 365
            ends = [gate._g7(spot, row["strike"], years, v, put) for v in gate._U(row, spot, years, put) or (None,)]
            gate._req(None not in ends and min(ends) - 0.005 <= row["delta"] <= max(ends) + 0.005, "IDEA_DELTA")
    if name == NAMES[0]:
        gate._req(checked[0]["limit"] <= rule["max_cost_of_price"] * spot + 1e-9, "IDEA_COST")
    else:
        cost, width = checked[0]["limit"] - checked[1]["limit"], checked[1]["strike"] - checked[0]["strike"]
        gate._req(0 < cost <= rule["max_cost_of_width"] * width + 1e-9, "IDEA_COST")
