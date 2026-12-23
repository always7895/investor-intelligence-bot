// @ts-nocheck
// v19.5.0 release review: live cards use the revenue, share count, close and listing that belong together. Figures are Yahoo's of 2026-12-24.
import { describe, expect, it, vi } from "vitest";
import { assertLineMessages, eventIsFresh } from "../src/line-messages";
import { buildLiveGlobalCompanyMessages, fetchLiveGlobalEquity, parseFundamentals, resolveMultilingualSymbol, serenityQuickScreen } from "../src/v213/global-live";
import { V213BroadcastDedupe, V213FriendQaGate, broadcastV342Sec } from "../src/v213/v342-line";
import * as h from "./test-harness";

const NOW = "2026-12-23T15:30:00Z"; // Wednesday, one hour into the US session
const DAY = 86400;
const seconds = (iso) => Date.parse(iso) / 1000;
const live = (fetcher) => ({ V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetcher });
const quarters = ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"];
const years = ["2023-12-31", "2024-12-31", "2025-12-31"];
const series = (rows, ccy = "USD") => ({ timeseries: { result: Object.entries(rows).map(([type, values]) => {
  const days = type.startsWith("annual") ? years : quarters;
  return h.tsRow(type, values.map((v, i) => [days[i], v, ccy]).filter(([, v]) => v !== null));
}) } });
const fund = (rows, { px = 10, ccy = "USD", sym = "ZZ", splits = [], counts = [] } = {}) => parseFundamentals(series(rows, ccy), px, ccy, sym, null, splits, counts);

// Two years of weekday bars; `empty` is a day whose close Yahoo left out.
const bars = (last, { empty = null, meta = {} } = {}) => {
  const days = [];
  for (let t = seconds(`${last}T14:30:00Z`); days.length < 520; t -= DAY) if (![0, 6].includes(new Date(t * 1000).getUTCDay())) days.unshift(t);
  const close = days.map((t, i) => (new Date(t * 1000).toISOString().startsWith(empty) ? null : 100 + i / 10));
  return { chart: { result: [{
    meta: { currency: "USD", longName: "Example Corp", instrumentType: "EQUITY", regularMarketTime: seconds(NOW), regularMarketPrice: 999, currentTradingPeriod: { regular: { end: seconds("2026-12-23T21:00:00Z") } }, ...meta },
    timestamp: days, indicators: { quote: [{ close }], adjclose: [{ adjclose: close }] },
  }] } };
};
const company = async (symbol, { rows = {}, ccy = "USD", summary = {}, counts = {}, financialData, routes = [] } = {}) => {
  vi.setSystemTime(Date.parse(NOW));
  h.stubCaches();
  const answer = summary && { quoteSummary: { result: [{ summaryDetail: { currency: ccy, ...summary }, defaultKeyStatistics: counts, financialData }] } };
  const net = h.fakeFetch([...h.yahooAuth("CRUMB"), ...routes, [/chart\/[^?]+\?range=2y/, bars("2026-12-23", { meta: { currency: ccy } })],
    [/fundamentals-timeseries/, series(rows, ccy)], ...(answer ? [[/quoteSummary/, answer]] : [])]);
  const eq = await fetchLiveGlobalEquity(live(net.fn), symbol, net.fn);
  const messages = buildLiveGlobalCompanyMessages(eq);
  assertLineMessages(messages);
  return { eq, text: h.textOf(messages) };
};

describe("revenue without excise tax and client incentives", () => {
  const NVO = {
    quarterlyOperatingRevenue: [74976, 79144, 96823, 78488, 79195], quarterlyGrossProfit: [57072, 63996, 83225, 61388, 60958], quarterlyCostOfRevenue: [17904, 15148, 13598, 17100, 18237],
    annualOperatingRevenue: [608645, 680563, 729423], annualGrossProfit: [196496, 245881, 250276], annualCostOfRevenue: [35765, 44522, 58788],
  };
  const PM = {
    quarterlyOperatingRevenue: [10845, 63573, 10146, 11192, 11438], quarterlyGrossProfit: [7361, 6802, 6905, 7659, 7854], quarterlyCostOfRevenue: [3484, 3560, 3241, 3533, 3584], quarterlyNetIncome: [3478, 2141, 2438, 2817, 3313],
    annualOperatingRevenue: [84578, 89441, 93859], annualGrossProfit: [22281, 24549, 27282], annualCostOfRevenue: [12893, 13329, 13366],
  };
  const V = { quarterlyOperatingRevenue: [13796, 13956, 14155, 14817, 15615], quarterlyGrossProfit: [8743, 8904, 9129, 8895, 9975], quarterlyCostOfRevenue: [1981, 1997, 2101, 2738, 2164], quarterlyNetIncome: [5090, 5853, 6021, 5628, 6002] };

  it("gives the growth and net margin Yahoo reports for Novo Nordisk, Philip Morris and Visa", () => {
    for (const [rows, growth, netMargin] of [[NVO, 0.056, null], [PM, 0.055, 0.248], [V, 0.132, 0.512]]) {
      const fin = fund(rows);
      expect(fin.revYoy).toBeCloseTo(growth, 3);
      expect(fin.revBasis).toBe("Q"); // not "last four quarters because of a tiny base"
      expect(fin.forensicFlags ?? []).not.toContain("TINY_BASE_YOY_CLAMP");
      if (netMargin) expect(fin.nm).toBeCloseTo(netMargin, 3);
    }
  });

  it("prefers a listed total, and never mixes two bases in one series", () => {
    expect(fund({ ...V, quarterlyTotalRevenue: [100, 100, 100, 100, 150] }).revYoy).toBeCloseTo(0.5, 9);
    for (let hole = 0; hole < 5; hole++) {
      const fin = fund({ ...V, quarterlyCostOfRevenue: V.quarterlyCostOfRevenue.map((v, i) => (i === hole ? null : v)) });
      expect(fin.revYoy).toBeCloseTo(15615 / 13796 - 1, 9);
    }
  });
});

describe("share count", () => {
  const yoy = (shares, counts) => fund({ quarterlyOperatingRevenue: [1, 1, 1, 1, 1], quarterlyOrdinarySharesNumber: shares }, { counts }).sharesYoy;

  it("reads a move between one class and all classes as no issuance (Carvana, Samsung)", () => {
    expect(yoy([705.89, 711.15, 715.02, 1099.525, 1102.359], [722.714, 1103.261])).toBeCloseTo(0.024, 3);
    expect(yoy([5828.2, 6630.2, 5792.6, 6566.6, 6511.9], [5709.6, 6511.9])).toBeCloseTo(-0.02, 3);
    expect(yoy([6630.2, 5792.6, 6566.6, 6511.9, 6500], [5700, 6500])).toBeCloseTo(-0.02, 3); // a year ago all classes, today all classes
    expect(yoy([1099.5, 1102.4, 722.7, 722.7, 722.7], [722.7, 1103.3])).toBeCloseTo(0.003, 3); // the way back is no buyback
  });

  it("keeps every real issuance", () => {
    const random = h.rng(1950);
    for (let round = 0; round < 300; round++) {
      const start = 100 + random() * 900, growth = 0.2 + random(), step = 1 + Math.floor(random() * 4);
      const shares = quarters.map((_, i) => (i < step ? start : start * (1 + growth)));
      const today = shares[4], classRatio = 1 + growth + (random() < 0.5 ? 0.05 : -0.05) * (1 + growth); // a second class of another size
      for (const counts of [[], [null, null], [today, today], [today / classRatio, today]]) expect(yoy(shares, counts)).toBeCloseTo(growth, 9);
    }
  });

  it("carries a split after the last report into the market value (SiTime 3:1, Keyence 5:1, reverse 1:10)", () => {
    const value = (splits) => fund({ quarterlyOperatingRevenue: [1, 1, 1, 1, 1], quarterlyOrdinarySharesNumber: [26, 26, 26, 26, 26.5] }, { px: 100, splits }).mcap;
    expect(value([])).toBeCloseTo(2650, 6);
    expect(value([["2026-12-07", 3]])).toBeCloseTo(7950, 6);
    expect(value([["2026-11-19", 5]])).toBeCloseTo(13250, 6);
    expect(value([["2026-11-19", 0.1]])).toBeCloseTo(265, 6);
    expect(value([["2026-08-01", 3]])).toBeCloseTo(2650, 6); // already in the reported count
  });
});

describe("live card", () => {
  const rows = { quarterlyOperatingRevenue: [100, 100, 100, 100, 120], quarterlyNetIncome: [10, 10, 10, 10, 10], quarterlyOrdinarySharesNumber: [10, 10, 10, 10, 15] };

  it("carries the class counts of quoteSummary into the dilution verdict", async () => {
    const shares = [705.89, 711.15, 715.02, 1099.525, 1102.359];
    const counts = { sharesOutstanding: { raw: 722.714 }, impliedSharesOutstanding: { raw: 1103.261 } };
    const { eq, text } = await company("ZZ", { rows: { ...rows, quarterlyOrdinarySharesNumber: shares }, summary: { marketCap: 9e9 }, counts });
    expect(eq.fin.sharesYoy).toBeCloseTo(0.024, 3);
    expect(text).not.toContain("稀釋否決");
  });

  it("does not give preferred shares and receipts the market value, P/E or dilution of the common stock", async () => {
    for (const [symbol, summary] of [["BAC-PL", { trailingPE: 321.4 }], ["BAC-PL", null], ["STRC", {}], ["005935.KS", { marketCap: 1e15 }]]) {
      const { eq, text } = await company(symbol, { rows, summary, ccy: symbol.endsWith(".KS") ? "KRW" : "USD" });
      expect([eq.fin.mcap, eq.fin.sharesYoy, eq.pe], symbol).toEqual([null, null, null]);
      expect(text).toContain("可能是優先股或存託憑證，不計");
      expect(text).not.toMatch(/稀釋否決|\dx（市值|321|幣別不同/);
    }
    for (const [symbol, summary] of [["ZZ", { marketCap: 5e9 }], ["ZZ", null], ["005930.KS", { marketCap: 5e9 }]]) {
      const { eq } = await company(symbol, { rows, summary, ccy: symbol.endsWith(".KS") ? "KRW" : "USD" });
      expect(eq.fin.mcap, symbol).toBeGreaterThan(0);
      expect(eq.fin.sharesYoy, symbol).toBeCloseTo(0.5, 9);
    }
  });

  it("does not take a market value in another currency", async () => {
    const { eq } = await company("ZZ", { rows, summary: { marketCap: 5e9, currency: "EUR" } });
    expect(eq.fin.mcap).toBeCloseTo(eq.px * 15, 6);
  });

  it("shows no P/E for a loss over four quarters (SpaceX)", async () => {
    const pe = async (income) => (await company("ZZ", { rows: { ...rows, quarterlyNetIncome: income }, summary: { marketCap: 5e9, trailingPE: 684.9 } })).text;
    const loss = await pe([1, 1, -50, 1, 1]), profit = await pe([1, 1, 1, 1, 1]);
    expect(loss).toContain("虧損，不適用");
    expect(loss).not.toContain("684.9");
    expect(profit).toContain("684.90x");
  });

  it("speaks of the arbitrage spread for the target only", async () => {
    const banner = async (symbol, ccy) => (await company(symbol, { rows, ccy, summary: { marketCap: 5e9 } })).text;
    const buyer = await banner("005930.KS", "KRW"), target = await banner("MOD", "USD");
    expect(buyer).toContain("待完成併購收購方（標的 MOD）");
    expect(buyer).not.toContain("套利價差");
    expect(target).toContain("期間股價受套利價差主導");
  });

  it("fills an empty previous close only from a quote of the same session", async () => {
    const day = (iso, prev) => ({ chart: { result: [{ meta: { regularMarketPrice: 999, currency: "USD", chartPreviousClose: prev, regularMarketTime: iso && seconds(iso) } }] } });
    const ask = async (quote) => {
      vi.setSystemTime(Date.parse(NOW));
      h.stubCaches();
      const net = h.fakeFetch([[/range=2y/, bars("2026-12-23", { empty: "2026-12-22" })], [/range=1d/, quote]]);
      const { date, px } = await fetchLiveGlobalEquity(live(net.fn), "ZZ", net.fn, false);
      return [date, px];
    };
    expect(await ask(day("2026-12-23T15:29:00Z", 170))).toEqual(["2026-12-22", 170]);
    // cached before the open: its "previous close" is the one of Monday, not of Tuesday
    for (const stale of ["2026-12-22T21:00:00Z", undefined]) expect(await ask(day(stale, 358))).toEqual(["2026-12-21", 100 + 517 / 10]);
  });
});

describe("company names", () => {
  const quote = (symbol, exchange, shortname, longname = shortname) => ({ symbol, exchange, quoteType: "EQUITY", shortname, longname });
  const find = async (typed, quotes) => {
    h.stubCaches();
    const net = h.fakeFetch([[/finance\/search/, { quotes }]]);
    return { symbol: (await resolveMultilingualSymbol(typed, { fetchFn: net.fn }))?.symbol ?? null, calls: net.calls.length };
  };

  it("opens the home listing for a name of several words", async () => {
    for (const [typed, want, ...quotes] of [
      ["Rolls Royce", "RR.L", quote("RYCEY", "OQX", "Rolls Royce Holdings plc"), quote("RLLCF", "OID", "Rolls Royce Holdings plc"), quote("RR.L", "LSE", "ROLLS-ROYCE HOLDINGS PLC ORD SH")],
      ["Coca Cola", "KO", quote("KO", "NYQ", "Coca-Cola Company (The)", "The Coca-Cola Company"), quote("KOF", "NYQ", "Coca Cola Femsa S.A.B. de C.V.")],
      ["General Electric", "GE", quote("GE", "NYQ", "GE Aerospace"), quote("POR", "NYQ", "Portland General Electric Co"), quote("GE.BA", "BUE", "GE AEROSPACE CEDEARS", "General Electric Company")],
      ["Exxon Mobil", "XOM", quote("XOM", "NYQ", "ExxonMobil Holdings Corporation"), quote("EXXO34.SA", "SAO", "EXXON MOBIL DRN", "ExxonMobil Holdings Corporation")],
      ["Exxon Mobil", "XOM", quote("XOM", "NYQ", "ExxonMobil Holdings Corporation")],
      ["Procter Gamble", "PG", quote("PG", "NYQ", "Procter & Gamble Company (The)")],
      ["Santa Fe Gold", null, quote("KO", "NYQ", "Coca-Cola Company (The)")],
    ]) expect((await find(typed, quotes)).symbol, typed).toBe(want);
  });

  it("knows Netflix and DBS in Chinese without a search, and never picks a Hong Kong warrant", async () => {
    for (const [typed, want] of [["奈飛", "NFLX"], ["奈飞", "NFLX"], ["星展", "D05.SI"]]) expect(await find(typed, [])).toEqual({ symbol: want, calls: 0 });
    const bank = [quote("63950.HK", "HKG", "EXAMPLE BANK (HONG KONG) LIMITED"), quote("80700.HK", "HKG", "EXAMPLE BANK-R")];
    expect((await find("Example Bank", bank)).symbol).toBe("80700.HK");
  });
});

// Numbers are written out: a test against the imported constant would follow any change of it.
describe("push and question limits", () => {
  const post = (object, body) => object.fetch("https://do.test", { method: "POST", body: JSON.stringify(body) }).then((r) => r.json());
  const digest = (n) => n.toString(16).padStart(64, "0");
  const ledger = async (used) => {
    const policy = await h.pushPolicy({ billing_month: "2026-12", reviewed_at: "2026-12-10T00:00:00.000Z", free_message_limit: 200 });
    const object = h.doNamespace(V213BroadcastDedupe).get("ledger");
    let n = 0;
    return async (day, usage = used) => {
      vi.setSystemTime(Date.parse(`${day}T04:00:00Z`));
      const answer = await post(object, { action: "reserve_push", policy, usage, operation_sha256: digest(++n), body_sha256: digest(n), day });
      return answer.error ?? answer.reserved;
    };
  };

  it("reserves two pushes a day", async () => {
    const reserve = await ledger(0);
    expect([await reserve("2026-12-23"), await reserve("2026-12-23"), await reserve("2026-12-23")]).toEqual([true, true, "LINE_PUSH_DAILY_LIMIT"]);
    expect(await reserve("2026-12-24")).toBe(true);
  });

  it("reserves the 200th free message of the month and no more, even while LINE reports an old count", async () => {
    const reserve = await ledger(199);
    expect([await reserve("2026-12-23"), await reserve("2026-12-23"), await reserve("2026-12-24")]).toEqual([true, "LINE_FREE_QUOTA_EXHAUSTED", "LINE_FREE_QUOTA_EXHAUSTED"]);
  });

  it("does not repeat a push whose delivery is unknown", async () => {
    for (const fault of ["netPush", "push500"]) {
      vi.setSystemTime(h.NOW);
      const month = new Date(h.NOW).toISOString().slice(0, 7), reviewed_at = new Date(h.NOW - 36e5).toISOString();
      const line = await h.lineWorld({}, { LINE_FREE_PUSH_POLICY: await h.pushPolicy({ billing_month: month, reviewed_at }) });
      await h.pairOwner(line.env);
      const api = { fault }, sent = h.lineApi(api);
      await expect(broadcastV342Sec(line.env, "test", h.NOW)).rejects.toThrow(/TRANSPORT_UNCERTAIN|PUSH_500/);
      api.fault = undefined;
      expect(await broadcastV342Sec(line.env, "test", h.NOW)).toMatchObject({ status: "delivery_unknown", sent: 0 });
      expect(sent).toEqual([]);
    }
  });

  it("answers a friend 20 times a minute and 400 times a day", async () => {
    const gate = h.doNamespace(V213FriendQaGate).get("gate"), start = Date.parse("2026-12-22T17:00:00Z"); // 01:00 in Taipei
    const ask = async (minute, times) => {
      vi.setSystemTime(start + minute * 6e4);
      let answered = 0;
      for (let i = 0; i < times; i++) answered += (await post(gate, { action: "admit", th: "friend-one", kind: "public" })).ok ? 1 : 0;
      return answered;
    };
    expect(await ask(0, 25)).toBe(20);
    for (let minute = 1; minute < 20; minute++) expect(await ask(minute, 20)).toBe(20);
    expect(await ask(20, 5)).toBe(0);
    expect(await ask(24 * 60, 5)).toBe(5);
  });

  it("drops an old webhook event: ten minutes, one day when LINE redelivers it", () => {
    vi.setSystemTime(Date.parse(NOW));
    const fresh = (age, redelivery) => eventIsFresh({ timestamp: Date.now() - age * 1000, ...(redelivery ? { deliveryContext: { isRedelivery: true } } : {}) }, {});
    expect([fresh(600), fresh(601), fresh(86400, true), fresh(86401, true)]).toEqual([true, false, true, false]);
  });
});

describe("lending funds and insurers without a gross profit", () => {
  // Ares Capital: Yahoo's operating revenue is -20.7%, SEC and Yahoo's own summary say -2.4%.
  const rows = { quarterlyOperatingRevenue: [782, 700, 690, 650, 620], quarterlyPretaxIncome: [300, 300, 300, 300, 300], quarterlyNetIncome: [500, 500, 500, 500, 503] };
  const card = ({ quarter = "2026-09-30", ...financialData }, more = {}) =>
    company("ZZ", { rows: { ...rows, ...more }, summary: { marketCap: 5e9 }, counts: { mostRecentQuarter: { raw: seconds(`${quarter}T00:00:00Z`) } }, financialData });
  const summary = { financialCurrency: "USD", revenueGrowth: { raw: -0.024 }, profitMargins: { raw: 0.283 }, totalRevenue: { raw: 3000 } };

  it("take growth and margin of the same quarter from the summary", async () => {
    const { eq, text } = await card(summary);
    expect([eq.fin.revYoy, eq.fin.nm]).toEqual([-0.024, 0.283]);
    expect(text).toContain("Yahoo 摘要");
  });

  it("keep their own figures when the summary is of another quarter or currency, or when a cost line exists", async () => {
    const own = 620 / 782 - 1;
    for (const [data, more] of [[{ ...summary, quarter: "2026-06-30" }], [{ ...summary, financialCurrency: "EUR" }], [summary, { quarterlyGrossProfit: [400, 400, 400, 400, 300], quarterlyCostOfRevenue: [382, 300, 290, 250, 320] }]]) {
      expect((await card(data, more)).eq.fin.revYoy).toBeCloseTo(own, 6);
    }
  });
});
