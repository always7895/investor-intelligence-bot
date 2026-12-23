// @ts-nocheck
// v19.5.0 live company card: grades and 利多／利空 instead of points, the next earnings date, returns of young listings.
import { describe, expect, it, vi } from "vitest";
import catalog from "../../config/bottleneck-search-catalog-v1.json";
import { assertLineMessages } from "../src/line-messages";
import { aliasSymbol, buildLiveGlobalCompanyMessages, fetchLiveGlobalEquity, parseChart, resolveGlobalOptionsLive, serenityQuickScreen, taifexEodSummary } from "../src/v213/global-live";
import { grade } from "../src/v213/live-signals";
import { suffixOf } from "../src/v213/v348-lookup";
import { MemoryKv, fakeFetch, rng, stubCaches, textOf, yahooAuth } from "./test-harness";

const NOW = "2026-12-23T22:00:00Z";
const seconds = (iso) => Date.parse(iso) / 1000;
const EQ = { sym: "ZZ", name: "Example Corp", ccy: "USD", type: "EQUITY", exch: "NYSE", px: 10, date: "2026-12-22", d1: 0.01, r6: 0.1, r1: 0.2, r2: 0.3, hi52: 12, lo52: 8, hv20: 0.3, hv60: 0.3, acuteBreak: null, listed: null, fin: null, edge: null, zh: null, pe: null, sector: null, industry: null };
const FIN = { asOf: "2026-09-30", asOfKind: "Q", ccy: "USD", revA: [70, 80, 90, 100], opA: [7, 8, 9, 10], revYoy: 0.1, revYoyQ: 0.1, revBasis: "Q", gm: 0.4, om: 0.1, omBasis: "OP", nm: 0.05, ni: 5, opAmt: 10, fcfm: 0.01, fcfAmt: 1, sharesYoy: 0.02, gmc: 0 };
const screen = (fin, eq = {}) => serenityQuickScreen({ ...EQ, ...eq, fin: { ...FIN, ...fin } });
const card = (eq) => {
  const messages = buildLiveGlobalCompanyMessages(eq);
  assertLineMessages(messages);
  return textOf(messages);
};
/** `count` weekday bars that end on 2026-12-23 and rise by `step` a day. */
const bars = (count, { listed = true, step = 0.001 } = {}) => {
  const days = [];
  for (let t = seconds("2026-12-23T14:30:00Z"); days.length < count; t -= 86400) if (![0, 6].includes(new Date(t * 1000).getUTCDay())) days.unshift(t);
  const closes = days.map((_, i) => 100 * (1 + step) ** i);
  return { chart: { result: [{
    meta: { currency: "USD", longName: "Example Corp", instrumentType: "EQUITY", firstTradeDate: listed ? days[0] : 0, regularMarketTime: days.at(-1), regularMarketPrice: closes.at(-1), currentTradingPeriod: { regular: { end: seconds("2026-12-23T21:00:00Z") } } },
    timestamp: days, indicators: { quote: [{ close: closes }], adjclose: [{ adjclose: closes }] },
  }] } };
};

describe("REQ-05 and REQ-16: no points and no slogan on a live card", () => {
  it("for any statement the card shows grades, fits LINE and prints no score", () => {
    const random = rng(1905);
    const any = (lo, hi) => (random() < 0.2 ? null : lo + random() * (hi - lo));
    for (let i = 0; i < 300; i++) {
      const fin = { ...FIN, revYoy: any(-0.9, 3), gm: any(-0.2, 1), om: any(-3, 0.6), nm: any(-3, 0.6), ni: any(-9, 9), opAmt: any(-9, 9), fcfm: any(-3, 0.9), sharesYoy: any(-0.3, 0.9), gmc: any(-0.2, 0.2), revYoyPrevQ: any(-0.5, 2), revA: [70, 80, 90, 100].map((v) => v * (0.5 + random())), opA: [7, 8, 9, 10].map((v) => v * (random() * 3 - 1)), sloanAccrual: any(-0.2, 0.4), arYoy: any(-0.3, 2), invYoy: any(-0.3, 2) };
      fin.revYoyQ = fin.revYoy;
      const text = card({ ...EQ, fin });
      expect(text).not.toMatch(/\d\/100|快篩|100x|\bv5\b|[A-Z]+_[A-Z]+/);
      expect(text).toMatch(/綜合 [高中低]｜稀釋|資料不足，不評等級｜稀釋|稀釋否決（/);
      expect(text).toMatch(/成長：(?:高|中|低|缺資料)（/);
      expect(text).toMatch(/利多|利空/); // both, one, or the line that says there is none
    }
  });

  it("grades use the marks of the sealed cards", () => {
    expect([0, 0.499, 0.5, 0.699, 0.7, 1].map(grade).join("")).toBe("低低中中高高");
  });

  it("dilution is passed, warned, vetoed or not checked", () => {
    const verdicts = [[0, "稀釋檢查通過"], [0.08, "稀釋警示"], [0.3, "稀釋否決"], [null, "稀釋檢查缺股數"]].map(([sharesYoy, word]) => [screen({ sharesYoy }).verdict, word]);
    for (const [verdict, word] of verdicts) expect(verdict).toContain(word);
    expect(verdicts[2][0]).not.toContain("綜合");
  });
});

describe("REQ-01: 利多 and 利空", () => {
  const has = (side, fin, text, eq) => screen(fin, eq).signals[side].includes(text);
  it("each fact is on its own side of its limit", () => {
    for (const [side, text, yes, no] of [
      ["good", "營收年增 20% 以上", { revYoy: 0.2 }, { revYoy: 0.19 }],
      ["good", "近兩季營收年增都在 20% 以上", { revYoy: 0.3, revYoyQ: 0.3, revYoyPrevQ: 0.3 }, { revYoy: 0.3, revYoyQ: 0.3, revYoyPrevQ: 0.1 }],
      ["good", "自由現金流為正", { fcfm: 0.01 }, { fcfm: 0 }],
      ["good", "毛利率擴張", { gmc: 0.02 }, { gmc: 0.019 }],
      ["good", "營業槓桿擴張", { revYoy: 0.2, opA: [7, 8, 9, 12] }, { revYoy: 0.2, opA: [7, 8, 9, 10] }],
      ["good", "股數未增加", { sharesYoy: 0 }, { sharesYoy: 0.01 }],
      ["bad", "營收年減", { revYoy: -0.05 }, { revYoy: -0.001 }],
      ["bad", "目前虧損", { ni: -1 }, { ni: 1 }],
      ["bad", "自由現金流為負", { fcfm: -0.01 }, { fcfm: 0.01 }],
      ["bad", "自由現金流為負", { fcfm: null, fcfAmt: -3 }, { fcfm: null, fcfAmt: null }],
      ["bad", "毛利率收斂須觀察", { gmc: -0.03 }, { gmc: -0.02 }],
      ["bad", "股數年增 20% 以上（稀釋否決）", { sharesYoy: 0.3 }, { sharesYoy: 0.1 }],
      ["bad", "庫存增速高於營收", { invYoy: 0.9 }, { invYoy: 0.1 }],
    ]) {
      expect(has(side, yes, text), `${text} ${JSON.stringify(yes)}`).toBe(true);
      expect(has(side, no, text), `${text} ${JSON.stringify(no)}`).toBe(false);
      expect(has(side === "good" ? "bad" : "good", yes, text), text).toBe(false);
    }
  });

  it("a bank gets no cash-flow signal, a name without statements no line at all", () => {
    expect(screen({ omBasis: "PTX", fcfm: -0.5 }).signals.bad).toEqual([]);
    expect(card(EQ)).not.toMatch(/利多|利空/);
    expect(card({ ...EQ, fin: { ...FIN, fcfm: 0 } })).toContain("財報數字沒有明確的利多或利空");
    expect(card({ ...EQ, fin: FIN })).toMatch(/"利多".*"自由現金流為正"/);
  });
});

describe("REQ-12: the third return tile is never empty for a young name", () => {
  it("cumulative under one year, yearly up to two years, two-year figure after that", () => {
    vi.setSystemTime(Date.parse(NOW));
    const tile = (count, options) => {
      const eq = parseChart(bars(count, options), "ZZ");
      return { eq, text: card({ ...EQ, ...eq, exch: "NYSE" }) };
    };
    const young = tile(150);
    expect(young.eq.r2).toBeNull();
    expect(young.text).toMatch(/自上市累計/);
    expect(young.text).toContain(`+${((1.001 ** 149 - 1) * 100).toFixed(1)}%`);
    expect(young.text).toContain("7 個月，未滿一年不年化");
    const older = tile(400);
    const years = (older.eq.r2s[1]);
    expect(years).toBeGreaterThan(1.4);
    expect(older.text).toContain("自上市年化");
    expect(older.text).toContain(`+${((1.001 ** 399) ** (1 / years) * 100 - 100).toFixed(1)}%`);
    expect(older.text).toContain("1.5 年");
    expect(tile(400, { listed: false }).text).toContain("自最早報價年化");
    const full = tile(520);
    expect(full.eq.r2s).toBeNull();
    expect(full.text).toContain("2Y 年化");
    expect(tile(3).text).toContain("不到 1 個月");
  });
});

describe("REQ-07: next earnings date", () => {
  it("comes with the quoteSummary call and costs no extra request", async () => {
    vi.setSystemTime(Date.parse(NOW));
    const run = async (calendarEvents) => {
      stubCaches();
      const net = fakeFetch([...yahooAuth("NEWCRUMB22", "A3=c"), [/quoteSummary\/ZZ/, { quoteSummary: { result: [{ summaryDetail: { currency: "USD" }, calendarEvents }] } }], [/chart\/ZZ/, bars(520)]]);
      const eq = await fetchLiveGlobalEquity({ V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: net.fn }, "ZZ", net.fn);
      return { text: card(eq), summaries: net.calls.filter((c) => c.url.includes("quoteSummary")) };
    };
    const known = await run({ earnings: { earningsDate: [{ raw: seconds("2027-02-24T21:00:00Z") }], isEarningsDateEstimate: true } });
    for (const part of ["下次財報（Yahoo）", "2027-02-24（預估，可能變動）"]) expect(known.text).toContain(part);
    expect(known.summaries).toHaveLength(1);
    expect(known.summaries[0].url).toContain("calendarEvents");
    expect((await run({})).text).toContain("財報日未知");
    expect(card({ ...EQ, type: "ETF" })).not.toContain("下次財報");
  });
});

describe("codes and names", () => {
  it("options of a Taiwan code with the wrong board suffix open the listed one", async () => {
    vi.setSystemTime(Date.parse(NOW));
    stubCaches();
    const net = fakeFetch([[/openapi\.twse/, [{ "公司代號": "2330", "公司簡稱": "台積電", "公司名稱": "台積電" }]], [/tpex/, [{ SecuritiesCompanyCode: "3324", CompanyName: "雙鴻科技", CompanyAbbreviation: "雙鴻" }]], [/chart\/3324\.TWO/, bars(520)]]);
    const env = { PUBLIC_CACHE: new MemoryKv(), V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: net.fn };
    const text = textOf(await resolveGlobalOptionsLive(env, { typed: "3324.TW", period: "weekly", explicit: false, label: "每週期權" }));
    expect(text).toContain("3324.TWO");
    expect(net.calls.some((c) => /chart\/3324\.TW\?/.test(c.url))).toBe(false);
  });

  it("every company alias opens exactly one listing", () => {
    const seen = new Map();
    for (const [name, symbol] of Object.entries(catalog.stock_aliases)) {
      expect(aliasSymbol(name), name).toBe(symbol);
      expect(aliasSymbol(name.toLowerCase()), name).toBe(symbol);
      const key = name.normalize("NFKC").toUpperCase();
      expect(seen.get(key) ?? symbol, name).toBe(symbol);
      seen.set(key, symbol);
      expect(suffixOf(symbol) !== null || /^[A-Z]{1,5}(?:-[A-Z])?$/.test(symbol), `${name} ${symbol}`).toBe(true);
    }
    expect(["SIEMENS", "FOXCONN", "LILLY", "SUPERMICRO", "MOUTAI", "DISNEY", "FACEBOOK", "PHILIPS", "MAERSK", "VESTAS", "RAYTHEON", "MEITUAN", "NEXTRACKER"].map(aliasSymbol))
      .toEqual(["SIE.DE", "2317.TW", "LLY", "SMCI", "600519.SS", "DIS", "META", "PHIA.AS", "MAERSK-B.CO", "VWS.CO", "RTX", "3690.HK", "NXT"]);
  });
});

describe("TAIFEX over the Lunar New Year", () => {
  it("keeps the last trading day for 12 days and carries the earnings date", async () => {
    const summary = (now) => {
      vi.setSystemTime(Date.parse(now));
      const doc = { schema: "v213-taifex-eod-v1", trade_date: "2027-02-03", symbols: { "2330.TW": { contract: "CDO", ed: ["2027-04-15", 1], expiries: [{ e: "202703", c: [[2000, 1, 5, 2]], p: [[1900, 1, 4, 2]] }] } } };
      return taifexEodSummary({ integrity: "sealed", hasSealedObject: () => true, json: async () => doc }, "CDO");
    };
    expect(await summary("2027-02-14T12:00:00Z")).toMatchObject({ month: "202703", ed: ["2027-04-15", 1] });
    expect(await summary("2027-02-15T12:00:00Z")).toBeNull();
  });
});
