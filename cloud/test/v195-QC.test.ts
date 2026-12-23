// @ts-nocheck
// v19.5.0 completeness: every field of a live card shows a value or its reason, and no value comes from the wrong period.
import {describe, expect, it, vi} from "vitest";
import markets from "../../config/markets-v1.json";
import {assertLineMessages} from "../src/line-messages";
import {buildLiveGlobalCompanyMessages, fetchLiveGlobalEquity, parseChart, parseFundamentals, resolveGlobalOptionsLive, serenityQuickScreen} from "../src/v213/global-live";
import {v342BareTickerToken} from "../src/v213/v342-sec-growth";
import {fakeFetch, lineWorld, rng, stubCaches, textOf, tsRow, yahooAuth} from "./test-harness";

const DAY = 86400;
const NOW = "2026-12-23T15:30:00Z"; // Wednesday, one hour into the US session
const at = (iso = NOW) => vi.setSystemTime(Date.parse(iso));
const seconds = iso => Date.parse(iso) / 1000;
const live = fetchFn => ({V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetchFn});
const fund = (rows, {px = 10, ccy = "USD", sym = "ZZ", mcap = null} = {}) =>
  parseFundamentals({timeseries: {result: Object.entries(rows).map(([type, xs]) => tsRow(type, xs))}}, px, ccy, sym, mcap, []);
const card = eq => {
  const messages = buildLiveGlobalCompanyMessages(eq);
  assertLineMessages(messages);
  return textOf(messages);
};
const EQ = {sym: "ZZ", name: "Example Corp", ccy: "USD", type: "EQUITY", exch: "NYSE", px: 10, date: "2026-12-22", d1: 0.01, r6: 0.1, r1: 0.2, r2: 0.3, hi52: 12, lo52: 8, hv20: 0.3, hv60: 0.3, acuteBreak: null, listed: null, fin: null, edge: null, zh: null, pe: null, sector: null, industry: null};

// Two years of weekday bars. `empty` lists days whose close Yahoo left out.
const bars = (last, count, {empty = [], first = null, price = i => 100 + i / 10, ...meta} = {}) => {
  const days = [];
  for (let t = seconds(`${last}T14:30:00Z`); days.length < count; t -= DAY) if (![0, 6].includes(new Date(t * 1000).getUTCDay())) days.unshift(t);
  const closes = days.map((t, i) => empty.includes(new Date(t * 1000).toISOString().slice(0, 10)) ? null : price(i));
  return {chart: {result: [{
    meta: {currency: "USD", longName: "Example Corp", instrumentType: "EQUITY", firstTradeDate: first ? seconds(`${first}T14:30:00Z`) : 0, regularMarketTime: seconds(NOW), regularMarketPrice: 999, currentTradingPeriod: {regular: {end: seconds("2026-12-23T21:00:00Z")}}, ...meta},
    timestamp: days, indicators: {quote: [{close: closes}], adjclose: [{adjclose: closes}]},
  }]}};
};

describe("live prices", () => {
  it("fills the previous close that Yahoo leaves empty during the session", async () => {
    at();
    stubCaches();
    const net = fakeFetch([
      [/chart\/ZZ\?range=2y/, bars("2026-12-23", 520, {empty: ["2026-12-22"]})],
      [/chart\/ZZ\?range=1d/, {chart: {result: [{meta: {regularMarketPrice: 999, regularMarketTime: seconds(NOW), currency: "USD", chartPreviousClose: 170}}]}}],
    ]);
    const eq = await fetchLiveGlobalEquity(live(net.fn), "ZZ", net.fn, false);
    expect(eq.date).toBe("2026-12-22");
    expect(eq.px).toBe(170);
    expect(eq.d1).toBeCloseTo(170 / (100 + 517 / 10) - 1, 9);
  });

  it("fills it after the close as well, so the daily change covers one day", async () => {
    at("2026-12-23T22:00:00Z");
    stubCaches();
    const net = fakeFetch([
      [/chart\/ZZ\?range=2y/, bars("2026-12-23", 520, {empty: ["2026-12-22", "2026-12-23"], regularMarketPrice: 187, regularMarketTime: seconds("2026-12-23T21:00:00Z")})],
      [/chart\/ZZ\?range=1d/, {chart: {result: [{meta: {regularMarketPrice: 187, regularMarketTime: seconds("2026-12-23T21:00:00Z"), currency: "USD", chartPreviousClose: 170}}]}}],
    ]);
    const eq = await fetchLiveGlobalEquity(live(net.fn), "ZZ", net.fn, false);
    expect([eq.date, eq.px]).toEqual(["2026-12-23", 187]);
    expect(eq.d1).toBeCloseTo(0.1, 9);
  });

  // Yahoo 2026-12-23T17:00Z for 2330.TW: the next session is announced, the bar of the last one is still empty
  it("shows the last close, not the one before it, between the close and the next open", async () => {
    at("2026-12-23T04:00:00Z");
    stubCaches();
    const net = fakeFetch([
      [/chart\/ZZ\?range=2y/, bars("2026-12-22", 520, {empty: ["2026-12-22"], regularMarketPrice: 2065, regularMarketTime: seconds("2026-12-22T21:00:00Z")})],
      [/chart\/ZZ\?range=1d/, {chart: {result: [{meta: {regularMarketPrice: 2065, currency: "USD", chartPreviousClose: 2145}}]}}],
    ]);
    const eq = await fetchLiveGlobalEquity(live(net.fn), "ZZ", net.fn, false);
    expect([eq.date, eq.px]).toEqual(["2026-12-22", 2065]);
    expect(net.calls.some(c => /range=1d/.test(c.url))).toBe(false);
  });

  it("asks for no second chart when the previous close is there", async () => {
    at();
    stubCaches();
    const net = fakeFetch([[/chart\/ZZ\?range=2y/, bars("2026-12-23", 520)]]);
    expect((await fetchLiveGlobalEquity(live(net.fn), "ZZ", net.fn, false)).date).toBe("2026-12-22");
    expect(net.calls.some(c => /range=1d/.test(c.url))).toBe(false);
  });

  it("takes BSE history from the NSE line of the same company only", async () => {
    at();
    for (const [name, filled] of [["Example Corp", true], ["Another Company", false]]) {
      stubCaches();
      const net = fakeFetch([
        [/chart\/ZZ\.BO\?range=2y/, bars("2026-12-23", 28, {currency: "INR"})],
        [/chart\/ZZ\.NS\?range=2y/, bars("2026-12-23", 520, {currency: "INR", longName: name})],
      ]);
      const eq = await fetchLiveGlobalEquity(live(net.fn), "ZZ.BO", net.fn, false);
      expect(eq.r1 !== null, name).toBe(filled);
      expect(textOf(card(eq)).includes("NSE 掛牌"), name).toBe(filled);
    }
  });

  it("tells a young listing from missing history", () => {
    at();
    const young = parseChart(bars("2026-12-23", 60, {first: "2026-10-01"}), "ZZ");
    const holes = parseChart(bars("2026-12-23", 60, {first: "1999-01-04"}), "ZZ");
    expect(young.listed).toBe("2026-10-01");
    expect(card({...EQ, ...young})).toContain("2026-10-01 掛牌，未滿期");
    expect(card({...EQ, ...holes})).toContain("來源缺較早日線");
    expect(card({...EQ, ...holes})).toContain("可得日線區間（未滿 52 週）");
  });
});

describe("live statements", () => {
  it("never reads two years of growth as one when Yahoo drops a fiscal year", () => {
    const random = rng(1955);
    for (let i = 0; i < 200; i++) {
      const years = ["2023-06-30", "2024-06-30", "2025-06-30", "2026-06-30"], revenue = years.map(() => 50 + random() * 100);
      const dropped = Math.floor(random() * 3);
      const rows = years.map((d, k) => [d, revenue[k]]).filter((_, k) => k !== dropped);
      const fin = fund({annualTotalRevenue: rows, annualOperatingIncome: rows.map(([d, v]) => [d, v / 10])});
      expect(fin.revA).toEqual(revenue.map((v, k) => k === dropped ? null : v));
      expect(fin.opA.map(v => v === null)).toEqual(revenue.map((_, k) => k === dropped));
      const text = serenityQuickScreen({...EQ, fin}).lines.join("\n");
      if (dropped > 0) expect(text).toContain("2 年營收堆疊 缺連續年度");
      if (dropped === 2) expect(text).toContain("年變 缺連續年度");
    }
  });

  it("shows amounts, not ratios, for a company without revenue", () => {
    const quarters = ["2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"];
    const fin = fund({quarterlyNetIncome: quarters.map(d => [d, -25e6]), quarterlyOperatingIncome: quarters.map(d => [d, -30e6]), quarterlyFreeCashFlow: quarters.map(d => [d, -20e6])}, {mcap: 5e8});
    expect(fin).toMatchObject({noRev: true, ni: -100e6, asOf: "2026-09-30", asOfKind: "Q", nm: null, fcfm: null});
    const text = card({...EQ, fin});
    for (const part of ["USD -100M", "USD -120M", "USD -80M", "未列營收", "虧損，不適用", "期末 2026-09-30"]) expect(text).toContain(part);
    expect(text).not.toContain("來源沒有此代碼的財報");
  });

  it("does not turn a loss into a positive margin when revenue is negative", () => {
    const fin = fund({annualTotalRevenue: [["2024-12-31", -5e6], ["2025-12-31", -8e6]], annualNetIncome: [["2024-12-31", -6e6], ["2025-12-31", -9e6]], annualPretaxIncome: [["2025-12-31", -9e6]]});
    expect(fin.nm).toBeNull();
    expect(fin.om).toBeNull();
    expect(card({...EQ, fin})).toContain("營收為負，比率無意義");
  });

  it("derives P/E from market cap and net income only in one currency", () => {
    const fin = ccy => fund({annualTotalRevenue: [["2025-12-31", 100e6, ccy]], annualNetIncome: [["2025-12-31", 10e6, ccy]]}, {mcap: 200e6});
    expect(card({...EQ, fin: fin("USD")})).toContain("20.00x（市值÷最近財年淨利）");
    expect(card({...EQ, fin: fin("CNY")})).toContain("財報幣別不同，不換算");
    expect(card({...EQ, pe: 17.5, fin: fin("CNY")})).toContain("17.50x");
  });

  it("leaves no field of a card bare, whatever is missing", () => {
    const random = rng(1956), maybe = v => random() < 0.5 ? null : v;
    const types = ["TotalRevenue", "NetIncome", "OperatingIncome", "GrossProfit", "FreeCashFlow", "OrdinarySharesNumber", "RepurchaseOfCapitalStock"];
    for (let i = 0; i < 300; i++) {
      const rows = {};
      for (const type of types) {
        if (random() < 0.5) rows[`annual${type}`] = ["2024-12-31", "2025-12-31"].map(d => [d, 1e6 * (1 + random())]);
        if (random() < 0.5) rows[`quarterly${type}`] = ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"].map(d => [d, 1e6 * (1 + random())]);
      }
      const text = card({...EQ, r6: maybe(0.1), r1: maybe(0.1), r2: maybe(0.1), hv20: maybe(0.3), hv60: maybe(0.3), edge: {macro: {vix: 18, volRegime: "normal", riskFreeRate: 0.04}}, pe: maybe(12), sector: maybe("Industrials"), fin: fund(rows, {mcap: maybe(1e9)})});
      expect(text, JSON.stringify(rows)).not.toMatch(/缺(?=[｜，；）)])/);
      expect(text).toContain("本益比（TTM）");
    }
  });
});

describe("live profile", () => {
  const summary = (over = {}) => ({quoteSummary: {result: [{
    assetProfile: {sector: "Technology", industry: "Semiconductors"},
    summaryDetail: {marketCap: {raw: 5e9}, trailingPE: {raw: 21.5}, currency: "USD"},
    financialData: {totalRevenue: {raw: 2e9}, revenueGrowth: {raw: 0.2}, grossMargins: {raw: 0.4}, operatingMargins: {raw: 0}, profitMargins: {raw: 0.1}, financialCurrency: "USD"},
    defaultKeyStatistics: {mostRecentQuarter: {raw: seconds("2026-09-30T00:00:00Z")}}, ...over,
  }]}});
  const fetchWith = async (body, series = {timeseries: {result: []}}) => {
    at();
    stubCaches();
    const net = fakeFetch([...yahooAuth("CRUMB"), [/chart\/ZZ\?range=2y/, bars("2026-12-23", 520)], [/fundamentals-timeseries/, series], [/quoteSummary\/ZZ\?/, body]]);
    return fetchLiveGlobalEquity(live(net.fn), "ZZ", net.fn);
  };

  it("classifies the company by the sector and industry of quoteSummary", async () => {
    const eq = await fetchWith(summary());
    expect(eq).toMatchObject({sector: "Technology", industry: "Semiconductors", pe: 21.5});
    expect(card(eq)).toContain("產業 Technology／Semiconductors");
    expect(card(eq)).not.toContain("未分類");
  });

  it("uses the Yahoo summary only without a statement series, and never an old or empty one", async () => {
    const eq = await fetchWith(summary());
    expect(eq.fin).toMatchObject({summary: true, revYoy: 0.2, gm: 0.4, om: null, nm: 0.1, asOf: "2026-09-30", mcap: 5e9});
    expect((await fetchWith(summary({defaultKeyStatistics: {mostRecentQuarter: {raw: seconds("2014-06-30T00:00:00Z")}}}))).fin?.summary).toBeUndefined();
    expect((await fetchWith(summary({financialData: {totalRevenue: {raw: 0}, grossMargins: {raw: 0.4}}}))).fin?.summary).toBeUndefined();
    const own = await fetchWith(summary(), {timeseries: {result: [tsRow("annualTotalRevenue", [["2024-12-31", 1e9], ["2025-12-31", 1.5e9]])]}});
    expect(own.fin.summary).toBeUndefined();
    expect(own.fin.revYoy).toBeCloseTo(0.5, 9);
  });
});

describe("symbols", () => {
  it("accepts a code that starts with a digit in every market of the registry", () => {
    for (const {suffix} of markets.markets) if (suffix) for (const stem of ["3IN", "5CF", "45C", "360", "02M", "63MOONS", "1A0"]) {
      expect(v342BareTickerToken(`${stem}${suffix}`), stem + suffix).toMatch(new RegExp(`^0?${stem}\\${suffix}$`));
    }
    for (const text of ["3.5", "10.AM", "2026.12.23", "5CF", "1.5X"]) expect(v342BareTickerToken(text), text).toBeNull();
  });
});

describe("US options without a usable quote", () => {
  const ask = async chain => {
    at();
    stubCaches();
    const world = await lineWorld();
    const net = fakeFetch([...yahooAuth("CRUMB"), [/finance\/options\/ZZQ\?/, {optionChain: {result: [chain]}}], [/chart\/ZZQ\?range=2y/, bars("2026-12-23", 520)]]);
    const messages = await resolveGlobalOptionsLive({...world.env, ...live(net.fn)}, {typed: "ZZQ", period: "monthly", label: "每月期權", explicit: true, isText: false}, net.fn);
    assertLineMessages(messages);
    return textOf(messages);
  };
  const expiry = seconds("2027-01-15T00:00:00Z");
  const leg = (strike, openInterest) => ({strike, bid: 0, ask: 0, lastPrice: 1.23, openInterest, volume: 1});

  it("shows open interest and last trades, and says why there is no strategy", async () => {
    const options = [{expirationDate: expiry, calls: [leg(150, 700), leg(160, 300)], puts: [leg(140, 500)]}];
    for (const [marketState, reason] of [["PRE", "美股非盤中"], ["REGULAR", "沒有流動性合格"]]) {
      const text = await ask({quote: {currency: "USD", regularMarketPrice: 151, marketState}, expirationDates: [expiry], options});
      for (const part of [reason, "買權 OI 1,000", "賣權 OI 500", "2027-01-15", "成交 1.23", "不是可執行報價"]) expect(text).toContain(part);
      expect(text).not.toContain("本輪封存期權資料未收錄此標的");
    }
  });

  it("says so when no option is listed on the stock", async () => {
    expect(await ask({quote: {currency: "USD", regularMarketPrice: 151, marketState: "REGULAR"}, expirationDates: [], options: []})).toContain("美國選擇權市場沒有 ZZQ 的掛牌期權");
  });
});
