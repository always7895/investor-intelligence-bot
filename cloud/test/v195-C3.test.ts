// @ts-nocheck
// v19.5.0 REQ-04 / REQ-07: protective put and bull call spread on live chains and on the option card.
import { describe, expect, it, vi } from "vitest";
import { assertLineMessages, flexToText } from "../src/line-messages";
import rules from "../../config/option-ideas-v1.json";
import fixture from "../../tests/fixtures/option-ideas.json";
import { liveOptionCycle } from "../src/v213/global-live";
import { ideaCards, ideaReason, putNumbers, readIdeas, spreadNumbers } from "../src/v213/option-ideas";
import { buildCoveredCallMessages, loadOptionCycle } from "../src/v213/options-products";
import { chart, fakeFetch, rng, stubCaches, textOf, yahooAuth } from "./test-harness";

const EXPIRY = "2027-01-15"; // a standard month in New York and Stockholm
const DAY = 864e5;
const live = (fetcher) => ({ V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetcher });

/** The live path of the Worker for one stored chain: Yahoo for USD, the Nasdaq Nordic order book for SEK. */
const liveQuote = async ({ spot, days, currency, calls, puts }, quoteFields = {}) => {
  vi.setSystemTime(Date.parse(EXPIRY) - days * DAY + 15.5 * 36e5);
  stubCaches();
  const seconds = Date.parse(EXPIRY) / 1000;
  const legs = (rows) => rows.map(([strike, bid, ask, openInterest]) => ({ strike, bid, ask, openInterest, contractSize: "REGULAR" }));
  const nordic = (put) => ([strike, bidPrice, askPrice, openInterest]) => ({
    assetClass: "OPTIONS", contractSize: 100, currency: "", expirationDate: EXPIRY, strikePrice: String(strike), bidPrice, askPrice, openInterest,
    fullName: `ABC 15JAN27 ${strike}${put ? "P" : "C"}`, symbol: `ABC7${put ? "M" : "A"}${strike}`,
  });
  const routes = currency === "USD"
    ? [[/finance\/options\/ABC\?/, { optionChain: { result: [{
      quote: { regularMarketPrice: spot, currency, quoteType: "EQUITY", ...quoteFields }, expirationDates: [seconds],
      options: [{ expirationDate: seconds, calls: legs(calls), puts: legs(puts) }],
    }] } }]]
    : [
      [/finance\/chart\/ABC\.ST/, chart(spot, "SEK")],
      [/nordic\/search/, { data: [{ instruments: [{ assetClass: "SHARES", symbol: "ABC", currency: "SEK", orderbookId: "TX1" }] }] }],
      [/TX1\/option-chain/, { data: { instrumentListing: { rows: [...calls.map(nordic(false)), ...puts.map(nordic(true))] } } }],
    ];
  const net = fakeFetch([[/%5EIRX/, chart(4)], ...yahooAuth("CRUMB"), ...routes]);
  return liveOptionCycle(live(net.fn), currency === "USD" ? "ABC" : "ABC.ST", "monthly", net.fn);
};

describe("choice", () => {
  it("is the choice of the Python collector for every stored chain", async () => {
    for (const chain of fixture.chains) {
      const quote = await liveQuote(chain);
      expect(quote, JSON.stringify(chain)).not.toBeNull();
      for (const [name, want] of Object.entries(chain.want)) {
        const got = quote.strategies[name];
        if ("unavailable" in want) { expect(got).toEqual(want); continue; }
        for (const [key, leg] of Object.entries(want)) {
          expect(got[key].slice(0, 4)).toEqual(leg.slice(0, 4)); // strike, bid, ask and limit price
          expect(Math.abs(got[key][4] - leg[4])).toBeLessThan(0.0006); // Python rounds the delta to three digits
        }
      }
    }
  });

  it("belongs to the monthly contract only", async () => {
    const chain = fixture.chains.find((c) => c.currency === "USD" && c.days > 20 && c.want.protective_put.put && c.want.bull_call_spread.buy);
    const ask = async (now, period, dates) => {
      vi.setSystemTime(Date.parse(now));
      stubCaches();
      const expiries = dates.map((d) => Date.parse(d) / 1000);
      const legs = (rows) => rows.map(([strike, bid, ask, openInterest]) => ({ strike, bid, ask, openInterest }));
      const answer = { optionChain: { result: [{ quote: { regularMarketPrice: chain.spot, currency: "USD" }, expirationDates: expiries, options: [{ expirationDate: expiries[0], calls: legs(chain.calls), puts: legs(chain.puts) }] }] } };
      const net = fakeFetch([...yahooAuth("CRUMB"), [/finance\/options\/ABC\?/, answer]]);
      return liveOptionCycle(live(net.fn), "ABC", period, net.fn);
    };
    const weekly = await ask("2027-01-04T15:30:00Z", "weekly", ["2027-01-08", EXPIRY]);
    expect(weekly.expiry).toBe("2027-01-08");
    expect(weekly.strategies).not.toHaveProperty("protective_put");
    const text = textOf(buildCoveredCallMessages(weekly, "每週期權"));
    expect(text).toContain("買 Put 與買 Call 價差列在每月期權");
    expect(text).not.toMatch(/保護性賣權|買權多頭價差/);
    // 2027-06-18 is a holiday, so the monthly contract ends on Thursday
    expect((await ask("2027-05-27T15:30:00Z", "monthly", ["2027-06-17"])).strategies).toHaveProperty("protective_put");
  });
});

describe("numbers", () => {
  it("cost, largest loss, largest gain and break-even agree with the payoff at 1,000 prices", () => {
    const random = rng(1950), between = (low, high) => low + random() * (high - low), cent = (v) => Math.round(v * 100) / 100;
    for (let i = 0; i < 1000; i++) {
      const spot = cent(between(5, 900)), end = random() < 0.1 ? 0 : spot * between(0, 3);
      const strike = cent(spot * between(0.6, 0.999)), limit = cent(spot * between(0.001, 0.04) + 0.01);
      const put = putNumbers(spot, [strike, limit, limit, limit, 0.25]);
      const shares = (price) => 100 * (price - spot + Math.max(strike - price, 0) - limit);
      expect(shares(end)).toBeGreaterThanOrEqual(-put.loss - 1e-6);
      expect(shares(strike)).toBeCloseTo(-put.loss, 6);
      expect(shares(put.breakEven)).toBeCloseTo(0, 6);
      expect(shares(end + spot * 10) - shares(end + spot * 9)).toBeGreaterThan(99 * spot); // no upper limit
      expect(put.cost).toBeCloseTo(100 * limit, 6);

      const low = cent(spot * between(1.001, 1.2)), high = cent(low + between(0.5, spot * 0.3 + 0.5));
      const received = cent(between(0.05, 5)), paid = cent(received + between(0.05, 0.4) * (high - low) + 0.01);
      const pair = spreadNumbers([low, paid, paid, paid, 0.5], [high, received, received, received, 0.25]);
      const calls = (price) => 100 * (Math.max(price - low, 0) - Math.max(price - high, 0) - paid + received);
      for (const price of [end, low, high, low + (high - low) * random()]) {
        expect(calls(price)).toBeGreaterThanOrEqual(-pair.loss - 1e-6);
        expect(calls(price)).toBeLessThanOrEqual(pair.gain + 1e-6);
      }
      expect(calls(low)).toBeCloseTo(-pair.loss, 6);
      expect(calls(high)).toBeCloseTo(pair.gain, 6);
      expect(calls(pair.breakEven)).toBeCloseTo(0, 6);
      expect(pair.cost).toBe(pair.loss);
      expect(pair.loss + pair.gain).toBeCloseTo(100 * (high - low), 6);
    }
  });
});

describe("card", () => {
  const put = { put: [126, 2.69, 2.73, 2.71, 0.25] };
  const spread = { buy: [137, 6.1, 6.25, 6.18, 0.503], sell: [149, 2.16, 2.25, 2.2, 0.243] };
  const quote = (strategies, more = {}) => ({
    ticker: "NVDA", strategy: "COVERED_CALL", expiry: EXPIRY, dte: 23, spot: 135.76, currency: "USD", multiplier: 100, quote_basis: "delayed",
    timestamp: "2026-12-23T17:05:00Z", source: "Nasdaq US option chain (public quote page API, delayed; Yahoo fallback)", provenance: "https://www.nasdaq.com/x",
    provider_id: "nasdaq_public_option_chain", jurisdiction: "US", venue: "US_LISTED_OPTIONS", instrument_kind: "equity_option", publication_scope: "public_line_quote",
    delta_model: "E1|Q,0,-|Q,0,-", monthly_rule: "THIRD_FRIDAY",
    suggestions: [{ role: "HIGH_STRIKE", strike: 156, bid: 1.2, ask: 1.24, mid: 1.22, limit_price: 1.22, premium_per_contract: 122, period_yield: 0.009, annualized_yield: 0.1426, upside_to_strike: 0.1491, delta: 0.15, delta_basis: "QUOTE_IMPLIED", iv: 0.48, oi: 900, volume: 80, spread_pct: 0.03 }],
    strategies: { csp: { unavailable: "x" }, collar: { unavailable: "y" }, ...strategies }, ...more,
  });
  const sealed = async (cycle, extra = {}) => {
    vi.setSystemTime(Date.parse("2026-12-23T17:10:00Z"));
    const doc = { schema: "v213-options-v2", generated_at: cycle.timestamp, options: { NVDA: { monthly: cycle, ...extra } } };
    const store = { integrity: "sealed", hasSealedObject: (k) => k === "v213:options:v2", text: async () => JSON.stringify(doc), json: async () => doc };
    const found = await loadOptionCycle(store, ["NVDA"], "monthly", Date.now());
    expect(found.status).toBe("FOUND");
    const messages = buildCoveredCallMessages(found.quote, "每月期權");
    assertLineMessages(messages);
    return { messages, text: flexToText(messages).map((m) => m.text).join("\n") };
  };

  it("shows strikes, limit, cost, loss, gain, break-even, days and when it fits", async () => {
    const { messages, text } = await sealed(quote({ protective_put: put, bull_call_spread: spread }), { _ed: ["2027-01-14", 1] });
    for (const part of ["五種期權策略", "3 / 5", "買 Put｜保護性賣權", "履約價 $126.00（-7.2%）", "$271.00／口", "$1,247.00（含成本）", "無上限", "$138.47（+2.0%）", "2027-01-15（23 天）", "適合：有 100 股，怕 1/15 前大跌",
      "買 Call｜多頭價差", "履約價 $137.00（+0.9%）", "履約價 $149.00（+9.8%）", "$3.98／股（兩腿一起下單）", "$398.00／口", "$398.00（就是成本）", "$802.00（到期漲過 $149.00）", "$140.98（+3.8%）", "適合：看好 1/15 前漲到 $149.00 附近"]) expect(text).toContain(part);
    expect(messages.map((m) => m.contents.contents.length)).toEqual([3, 2]); // overview, covered call, sources; then the two ideas
    const cards = [...messages[0].contents.contents.slice(0, 2), ...messages[1].contents.contents].map(textOf);
    for (const card of cards) expect(card).toContain("到期前有財報（1/14 預估）");
  });

  it("says that the earnings date is unknown and stays silent when it is far away", async () => {
    const cards = async (extra) => (await sealed(quote({ protective_put: put, bull_call_spread: spread }), extra)).messages[1].contents.contents.map(textOf);
    for (const card of await cards({})) expect(card).toContain("財報日未知");
    for (const card of await cards({ _ed: ["2027-03-24", 1] })) expect(card).not.toMatch(/財報/);
  });

  it("names the rule that failed, and the lost block of an older or damaged document", async () => {
    for (const name of ["protective_put", "bull_call_spread"]) {
      for (const rule of ["days", "quote", "delta", "liquid", "cost"]) {
        const reason = ideaReason(name, { unavailable: rule });
        expect(reason).toMatch(/[一-龥]{4}/);
        expect((await sealed(quote({ [name]: { unavailable: rule } }))).text).toContain(`無：${reason}`);
      }
    }
    expect(ideaReason("protective_put", { unavailable: "cost" })).toContain(`${rules.protective_put.max_cost_of_price * 100}%`);
    const crossed = { buy: [137, 6.25, 6.1, 6.18, 0.5], sell: spread.sell }, inverted = { buy: spread.sell, sell: spread.buy };
    for (const wrong of [crossed, inverted, { buy: spread.buy }, { buy: [...spread.buy.slice(0, 4), null], sell: spread.sell }, [], null]) {
      expect(readIdeas({ bull_call_spread: wrong }, 135.76, "拒絕")).toEqual({ bull_call_spread: { unavailable: "拒絕" } });
    }
    for (const wrong of [[136, 2.69, 2.73, 2.71, 0.25], [126, 0, 2.73, 2.71, 0.25], [126, 2.72, 2.73, 2.71, 0.25], [126, 2.69, 2.73, 2.74, 0.25]]) {
      expect((await sealed(quote({ protective_put: { put: wrong } }))).text).toContain("保護性賣權\n無：報價未通過驗證");
    }
    const old = await sealed(quote({}));
    expect(old.text).toContain("無：封存資料未提供此策略的篩選結果");
    expect(old.messages).toHaveLength(1);
  });

  it("replaces the quote-only card when a covered call is missing but an idea exists", async () => {
    const observation = { kind: "TWO_SIDED", strike: 156, bid: 1.2, ask: 1.24, last: null, annualized_yield: 0.14, oi: 900, volume: 80 };
    const none = { cc: { unavailable: "z" }, bull_call_spread: { unavailable: "liquid" } };
    const without = await sealed(quote({ ...none, protective_put: { unavailable: "cost" } }, { suggestions: [], quote_observation: observation }));
    expect(without.text).toContain("報價觀察");
    expect(without.text).toContain(`保護性賣權：無：${ideaReason("protective_put", { unavailable: "cost" })}`);
    const withPut = await sealed(quote({ ...none, protective_put: put }, { suggestions: [], quote_observation: observation }));
    expect(withPut.text).toContain("買 Put｜保護性賣權");
    expect(withPut.text).toContain("1 / 5");
  });

  it("keeps the earnings date of the live chain", async () => {
    const seconds = Date.parse("2027-01-12T21:00:00Z") / 1000;
    const chain = fixture.chains.find((c) => c.currency === "USD" && c.want.protective_put.put && c.days > 10);
    const quoted = await liveQuote(chain, { earningsTimestampStart: seconds, earningsTimestampEnd: seconds, isEarningsDateEstimate: false });
    expect(ideaCards(quoted, { money: String, quote: String, percent: String }, []).length).toBeGreaterThan(0);
    expect(textOf(buildCoveredCallMessages(quoted, "每月期權"))).toContain("到期前有財報（1/12）");
  });
});
