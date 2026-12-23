// @ts-nocheck
import { expect, it, vi } from "vitest";
import { flexToText } from "../src/line-messages";
import { aliasSymbol, liveOptionCycle } from "../src/v213/global-live";
import { buildCoveredCallMessages, loadOptionCycle } from "../src/v213/options-products";
import { fakeFetch, stubCaches, yahooAuth } from "./test-harness";
import { radarBubbles, radarText, buildBottleneckTopicMessages } from "../src/v213/v352-ux";

/** Growth that is not the latest quarter must say so in every list, not only in the Top20. */
const x = { "005930.KS": { yB: "年度累計" }, MU: {} };
const rdr = { asof: "2026-12-22", rows: [[1, "005930.KS", "KR", 594463, 1.269, 0.64, "", "半導體"], [2, "MU", "US", 90000, 1.1, 0.5, "", "半導體"]], names: { "005930.KS": "三星電子", MU: "美光科技" } };
const vm = { x, rdr, gt20: { rows: [], names: rdr.names }, rows: [], bnk: { asof: "2026-12-22", items: { "005930.KS": ["K", null, 83, 1.269, 0.64, "半導體"], MU: ["K", null, 82, 1.1, 0.5, "半導體"] } } };

it("radar and topic lists mark cumulative growth", () => {
  const text = radarText(rdr, vm);
  expect(text).toMatch(/005930\.KS[^\n]*年度累計年增/);
  expect(text).not.toMatch(/ MU[^\n]*累計/);
  expect(JSON.stringify(radarBubbles(rdr, vm))).toContain("年度累計年增");
  const topic = JSON.stringify(buildBottleneckTopicMessages("memory", vm));
  expect(topic.match(/年度累計年增/g)?.length).toBe(1);
});

const quote = {
  ticker: "NVDA", strategy: "COVERED_CALL", expiry: "2027-01-15", dte: 23, spot: 135.76, currency: "USD", multiplier: 100, quote_basis: "delayed",
  timestamp: "2026-12-23T17:05:00Z", source: "Nasdaq US option chain (public quote page API, delayed; Yahoo fallback)", provenance: "https://www.nasdaq.com/x",
  provider_id: "nasdaq_public_option_chain", jurisdiction: "US", venue: "US_LISTED_OPTIONS", instrument_kind: "equity_option", publication_scope: "public_line_quote",
  delta_model: "E1|Q,0,-|Q,0,-", monthly_rule: "THIRD_FRIDAY", strategies: { csp: { unavailable: "x" }, collar: { unavailable: "y" } },
  suggestions: [{ role: "HIGH_STRIKE", strike: 155, bid: 1.24, ask: 1.28, mid: 1.26, limit_price: 1.26, premium_per_contract: 126, period_yield: 0.0093, annualized_yield: 0.1473, upside_to_strike: 0.1417, delta: 0.15, delta_basis: "QUOTE_IMPLIED", iv: 0.48, oi: 900, volume: 90 }],
};
const load = (more, now) => {
  const doc = { schema: "v213-options-v2", generated_at: new Date(now).toISOString().slice(0, 19) + "Z", options: { NVDA: { monthly: { ...quote, ...more } } } };
  const store = { integrity: "sealed", hasSealedObject: (k) => k === "v213:options:v2", text: async () => JSON.stringify(doc), json: async () => doc };
  return loadOptionCycle(store, ["NVDA"], "monthly", now);
};

it("an expired, old or odd-sized sealed option quote is never shown", async () => {
  const now = Date.parse("2026-12-23T17:10:00Z"), last = "2027-01-15T15:00:00Z";
  const found = await load({}, now);
  expect(found.status).toBe("FOUND");
  const text = flexToText(buildCoveredCallMessages(found.quote, "每月期權")).map((m) => m.text).join("\n");
  expect(text).toContain("損益兩平 $134.50｜最大獲利 $2,050.00／口"); // 155 - 135.76 + 1.26 = 20.50 a share
  expect((await load({ dte: 0, timestamp: last }, Date.parse("2027-01-15T15:10:00Z"))).status).toBe("FOUND");
  for (const [more, at] of [
    [{ dte: 0, timestamp: last }, "2027-01-15T21:30:00Z"], // after the close of the last day
    [{ dte: 0, timestamp: "2027-01-15T20:50:00Z" }, "2027-01-16T05:30:00Z"],
    [{ timestamp: "2026-12-20T17:05:00Z" }, "2026-12-23T17:10:00Z"],
    [{ multiplier: 10 }, "2026-12-23T17:10:00Z"],
  ]) expect((await load(more, Date.parse(at))).status, JSON.stringify(more)).not.toBe("FOUND");
});

it("a strike from before a split is no proposal, live or sealed", async () => {
  const now = Date.parse("2026-12-23T17:10:00Z"), row = { ...quote.suggestions[0], strike: 420, upside_to_strike: 2.09 };
  expect((await load({ suggestions: [row] }, now)).status).not.toBe("FOUND"); // 3.1 times the price
  expect((await load({ suggestions: [{ ...row, strike: 400, upside_to_strike: 1.95 }] }, now)).status).toBe("FOUND");
  const leg = (strike, bid, ask) => ({ strike, bid, ask, openInterest: 900, volume: 90 });
  const live = async (far) => {
    vi.useFakeTimers(); vi.setSystemTime(now); stubCaches();
    const expiry = Date.parse("2027-01-15T00:00:00Z") / 1000;
    const answer = { optionChain: { result: [{ quote: { regularMarketPrice: 100, currency: "USD" }, expirationDates: [expiry], options: [{ expirationDate: expiry, calls: [leg(far, 0.5, 0.52)], puts: [] }] }] } };
    const net = fakeFetch([...yahooAuth("CRUMB"), [/finance\/options\/ABC\?/, answer]]);
    const got = await liveOptionCycle({ V342_GLOBAL_LIVE_ENABLED: "true" }, "ABC", "monthly", net.fn);
    vi.useRealTimers(); vi.unstubAllGlobals();
    return (got?.suggestions ?? []).map((s) => s.strike);
  };
  expect(await live(290)).toEqual([290]);
  expect(await live(310)).toEqual([]);
});

it("well-known Chinese names open the company itself", () => {
  const names = { 通用電氣: "GE", 西門子: "SIE.DE", 星展銀行: "D05.SI", 愛馬仕: "RMS.PA", 空中巴士: "AIR.PA" };
  for (const [name, symbol] of Object.entries(names)) expect(aliasSymbol(name), name).toBe(symbol);
});
