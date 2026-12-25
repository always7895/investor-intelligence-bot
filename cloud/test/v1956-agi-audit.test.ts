// @ts-nocheck
import { describe, expect, it } from "vitest";
import { assertLineMessages } from "../src/line-messages";
import { isTwTradingDay, taifexExpiry } from "../src/v213/earnings-note";
import {
  buildLiveGlobalCompanyMessages,
  fetchLiveGlobalEquity,
  liveEstimate,
  parseFundamentals,
  serenityQuickScreen,
} from "../src/v213/global-live";
import { v342SecLineAnswer } from "../src/v213/v342-sec-growth";
import { lookupMessages } from "../src/v213/v348-lookup";
import { sealedGlobalCard } from "../src/v213/v352-ux";
import { REPORT, SCORE_WORDS, fakeFetch, lineWorld, stubCaches, textOf, yahooAuth } from "./test-harness";

const EQ = {
  sym: "ACME", name: "Acme Semi Corp", ccy: "USD", type: "EQUITY", exch: "NASDAQ",
  px: 120, date: "2026-12-22", d1: 0.02, r6: 0.25, r1: 0.45, r2: 0.35,
  hi52: 140, lo52: 75, hv20: 0.28, hv60: 0.32, acuteBreak: null, listed: null,
  fin: null, edge: null, zh: null, pe: 24, sector: "Technology", industry: "Semiconductor Equipment & Materials",
};

const tsItem = (type: string, rows: [string, number, string?][]) => ({
  meta: { type: [type] },
  [type]: rows.map(([d, v, c = "USD"]) => ({ asOfDate: d, currencyCode: c, reportedValue: { raw: v } })),
});

describe("v19.5.6 universal 12M price & order estimates across every queryable stock path", () => {
  it("computes Method B, Method A (2Y P/S percentiles), analyst consensus, and signed deferred-revenue order estimates", () => {
    const fin = {
      asOf: "2026-09-30", asOfKind: "Q", ccy: "USD", revTtm: 4e9, revYoy: 0.3, revYoyQ: 0.3, revYoyPrevQ: 0.25,
      revBasis: "Q", gm: 0.58, om: 0.28, omBasis: "OP", nm: 0.22, ni: 8.8e8, opAmt: 1.12e9, fcfm: 0.26, fcfAmt: 1.04e9,
      sbc: 0.04, ownerFcfm: 0.22, roic: 0.31, debt: 5e8, cash: 2.1e9, intCov: 28, mcap: 4.8e10, sharesYoy: -0.02,
      clr: 0.24, clYoy: 0.42, clAmt: 9.6e8, gmc: 0.03,
    };
    const estB = liveEstimate({ ...EQ, fin });
    expect(estB.pB).toBe("B");
    expect(estB.p12).toBeGreaterThan(25);
    expect(estB.oB).toBe("R");
    expect(estB.o12).toBe(42);
    expect(estB.oA).toEqual([9.6e8, "USD"]);

    const msgB = buildLiveGlobalCompanyMessages({ ...EQ, fin });
    assertLineMessages(msgB);
    const txtB = textOf(msgB);
    expect(txtB).toContain("12M 股價估");
    expect(txtB).toContain("訂單估 +42.0%（簽約）");
    expect(txtB).toContain("巴菲特護城河：ROIC 31.0%");
    expect(txtB).toContain("實質 FCF 率 +22.0%");
    expect(txtB).toContain("淨現金 USD 1.6B");
    expect(txtB).toContain("利息保障 28.0 倍");
    expect(txtB).toContain("EV／毛利");
    expect(txtB).not.toMatch(SCORE_WORDS);
    expect(txtB).not.toMatch(/\d\/100|快篩|100x|\bv5\b|[A-Z]+_[A-Z]+/);

    // Analyst consensus override (>= 3 analysts, matching currency)
    const estCons = liveEstimate({
      ...EQ,
      fin,
      consensus: { ccy: "USD", y: [{ p: "0y", end: "2026-12-31", v: 4.4e9, n: 12 }, { p: "+1y", end: "2027-12-31", v: 5.6e9, n: 12 }], q: [] },
    });
    expect(estCons.note).toContain("分析師共識");
    expect(estCons.p12).not.toBeNull();

    // Method A: >= 60 weekly closes + >= 4 contiguous quarters with 45-day lag and tight P/S spread
    const qr = [
      "2024-09-30", "2024-12-31", "2025-03-31", "2025-06-30",
      "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30",
    ].map((d, i) => ({ d, v: (900 + i * 30) * 1e6 }));
    const closesW: [string, number][] = [];
    for (let w = 75; w >= 0; w--) {
      const day = new Date(Date.UTC(2026, 11, 20) - w * 7 * 864e5).toISOString().slice(0, 10);
      closesW.push([day, 118 + (w % 5)]);
    }
    const estA = liveEstimate({ ...EQ, px: 120, closesW, fin: { ...fin, ttm: true, revYoy: 0.35, revYoyPrevQ: 0.35, qr } });
    expect(estA.pB).toBe("A");
    expect(estA.note).toContain("方法 A：P/S 兩年分位");

    // Consensus without valid y0.end falls back cleanly instead of treating +1y as 12M
    const badEndCons = liveEstimate({
      ...EQ,
      fin,
      consensus: { ccy: "USD", y: [{ p: "0y", end: null, v: 4.4e9, n: 12 }, { p: "+1y", end: null, v: 9.0e9, n: 12 }], q: [] },
    });
    expect(badEndCons.note).not.toContain("分析師共識");
  });

  it("covers ETFs, pending M&A targets, sealedGlobalCard without x, lookupMessages, evicted & SEC text cards", async () => {
    const etfTxt = textOf(buildLiveGlobalCompanyMessages({ ...EQ, sym: "0050.TW", ccy: "TWD", type: "ETF", fin: null }));
    expect(etfTxt).toContain("12M 股價估 —｜訂單估 —（ETF 追蹤指數，不推估個股成長）");
    expect(etfTxt).not.toContain("下次財報");
    expect(etfTxt).not.toMatch(SCORE_WORDS);

    const maEst = liveEstimate({ ...EQ, sym: "LITE", fin: { revTtm: 1000, revYoy: 0.25 } });
    expect(maEst.p12).toBeNull();
    expect(maEst.p12R).toContain("待完成併購標的");

    const sealedNoX = sealedGlobalCard("NOVO-B.CO", { nm: "Novo Nordisk", mkt: "DK", yoy: 0.22, ind: "生技醫療" });
    assertLineMessages(sealedNoX);
    const sealedTxt = textOf(sealedNoX);
    expect(sealedTxt).toContain("12M 股價估 —｜訂單估 —（本輪封存未收錄預估明細）");
    expect(sealedTxt).not.toMatch(SCORE_WORDS);

    const lk = lookupMessages({ row: { s: "X.OL", a: [], n: "Nordic Co", x: "OSE", c: "NOK", k: "NORWAY", i: null, cv: 0, src: "POOL" }, generatedAt: "2026-12-24T00:00:00Z" });
    expect(textOf(lk)).toContain("12M 股價估 —｜訂單估 —（即時報價暫不可用，僅顯示名錄身分）");

    // Offline SEC text fallback via v342SecLineAnswer when VM shards are absent
    const world = await lineWorld({}, { V342_GLOBAL_LIVE_ENABLED: "false" });
    const secAns = await v342SecLineAnswer(world.env, { intent: "unknown", normalized: `公司 ${REPORT.ranks[0].ticker} 文字` });
    expect(textOf(secAns)).toContain("12M 股價估");
    expect(textOf(secAns)).toContain("訂單估");
  });
});

describe("v19.5.6 Buffett forensics & non-financial PTX parity", () => {
  it("parses debt, equity, interest expense, ROIC, Owner FCF, and flags interest distress & FCF burn without misclassifying non-financial PTX", () => {
    const qs = ["2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"];
    const ts = {
      timeseries: {
        result: [
          tsItem("quarterlyTotalRevenue", [["2025-09-30", 200], ...qs.map((d) => [d, 260] as [string, number])]),
          tsItem("quarterlyCostOfRevenue", qs.map((d) => [d, 130])),
          tsItem("quarterlyGrossProfit", qs.map((d) => [d, 130])),
          tsItem("quarterlyOperatingIncome", qs.map((d) => [d, 20])),
          tsItem("quarterlyNetIncome", qs.map((d) => [d, -10])),
          tsItem("quarterlyOperatingCashFlow", qs.map((d) => [d, 10])),
          tsItem("quarterlyCapitalExpenditure", qs.map((d) => [d, -60])),
          tsItem("quarterlyStockBasedCompensation", qs.map((d) => [d, 15])),
          tsItem("quarterlyTotalDebt", [["2026-09-30", 1200]]),
          tsItem("quarterlyStockholdersEquity", [["2026-09-30", 600]]),
          tsItem("quarterlyCashAndCashEquivalents", [["2026-09-30", 200]]),
          tsItem("quarterlyInterestExpense", qs.map((d) => [d, 25])),
          tsItem("quarterlyCurrentDeferredRevenue", [["2025-09-30", 60], ["2026-09-30", 90]]),
        ],
      },
    };
    const f = parseFundamentals(ts, 50, "USD", "ACME", 5000)!;
    expect(f.debt).toBe(1200);
    expect(f.roic).toBeCloseTo((80 * 0.79) / (1200 + 600 - 200), 4);
    expect(f.intCov).toBeCloseTo(80 / 100, 4);
    expect(f.ownerFcfm).toBeCloseTo(f.fcfm - f.sbc, 4);
    expect(f.clAmt).toBe(90);

    const scr = serenityQuickScreen({ ...EQ, fin: f });
    expect(scr.signals?.bad).toContain("利息保障倍數不足");
    expect(scr.signals?.bad).toContain("自由現金流大幅流出");
    expect(scr.signals?.good).toContain("預收款與 RPO 支撐");
    expect(scr.signals?.good).toContain("合約負債與預收款增速領先營收");

    // Non-financial PTX filer (e.g. Japanese semiconductor equipment without OperatingIncome line)
    const jpTech = {
      ...EQ, sym: "6857.T", ccy: "JPY", sector: "Technology", industry: "Semiconductor Equipment & Materials",
      fin: { ...f, gm: null, omBasis: "PTX", fcfm: -0.25 },
    };
    const jpScr = serenityQuickScreen(jpTech);
    expect(jpScr.isBank).toBe(false);
    expect(jpScr.signals?.bad).toContain("自由現金流為負");
    expect(textOf(buildLiveGlobalCompanyMessages(jpTech))).not.toContain("金融業無毛利科目");

    // Real bank PTX filer stays isBank === true
    const bankScr = serenityQuickScreen({
      ...EQ, sym: "D05.SI", ccy: "SGD", sector: "Financial Services", industry: "Banks - Regional",
      fin: { ...f, gm: null, omBasis: "PTX", fcfm: -0.25 },
    });
    expect(bankScr.isBank).toBe(true);
    expect(bankScr.signals?.bad).not.toContain("自由現金流為負");
    expect(bankScr.signals?.bad).not.toContain("自由現金流大幅流出");
  });

  it("extracts earningsTrend revenue consensus in the single quoteSummary call", async () => {
    stubCaches();
    const days = Array.from({ length: 80 }, (_, i) => Math.floor(Date.UTC(2026, 9, 1) / 1000) + i * 86400)
      .filter((t) => ![0, 6].includes(new Date(t * 1000).getUTCDay()));
    const closes = days.map((_, i) => 100 + i * 0.5);
    const chart = {
      chart: {
        result: [{
          meta: { currency: "USD", longName: "Acme Corp", instrumentType: "EQUITY", regularMarketTime: days.at(-1), regularMarketPrice: closes.at(-1) },
          timestamp: days, indicators: { quote: [{ close: closes }], adjclose: [{ adjclose: closes }] },
        }],
      },
    };
    const qs = {
      quoteSummary: {
        result: [{
          summaryDetail: { currency: "USD", marketCap: { raw: 10e9 }, trailingPE: { raw: 25 } },
          financialData: {
            financialCurrency: "USD", totalRevenue: { raw: 2e9 }, revenueGrowth: { raw: 0.2 },
            grossMargins: { raw: 0.5 }, operatingMargins: { raw: 0.2 }, profitMargins: { raw: 0.15 },
            freeCashflow: { raw: 4e8 }, totalCash: { raw: 1e9 }, totalDebt: { raw: 2e8 },
          },
          defaultKeyStatistics: { mostRecentQuarter: { raw: Math.floor(Date.UTC(2026, 8, 30) / 1000) } },
          calendarEvents: {},
          earningsTrend: {
            trend: [
              { period: "0y", endDate: "2026-12-31", revenueEstimate: { avg: { raw: 2.2e9 }, numberOfAnalysts: { raw: 8 }, revenueCurrency: "USD" } },
              { period: "+1y", endDate: "2027-12-31", revenueEstimate: { avg: { raw: 2.8e9 }, numberOfAnalysts: { raw: 8 }, revenueCurrency: "USD" } },
            ],
          },
        }],
      },
    };
    const net = fakeFetch([...yahooAuth("CRUMB99", "B=1"), [/quoteSummary\/ACME/, qs], [/chart\/ACME/, chart], [/timeseries\/ACME/, { timeseries: { result: [] } }]]);
    const eq = await fetchLiveGlobalEquity({ V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: net.fn }, "ACME", net.fn);
    expect(eq?.consensus?.y).toHaveLength(2);
    expect(liveEstimate(eq).note).toContain("分析師共識");
    expect(net.calls.filter((c) => c.url.includes("quoteSummary"))).toHaveLength(1);
  });
});

describe("v19.5.6 perpetual 2028+ Taiwan trading calendar & TAIFEX rollover", () => {
  it("handles Lunar New Year, Dragon Boat, Mid-Autumn, and solar weekend make-ups perpetually beyond 2027", () => {
    // 2028 Lunar New Year's Day is Wed 2028-01-26 (bridge 01-24..01-28 closed, Mon 01-31 open)
    for (const d of ["2028-01-24", "2028-01-25", "2028-01-26", "2028-01-27", "2028-01-28"]) {
      expect(isTwTradingDay(d), d).toBe(false);
    }
    expect(isTwTradingDay("2028-01-31")).toBe(true);
    expect(taifexExpiry("202801W4")).toBe("2028-01-31");

    // 2028 Dragon Boat is Sun 2028-05-28 -> Mon 2028-05-29 observed holiday
    expect(isTwTradingDay("2028-05-29")).toBe(false);
    expect(isTwTradingDay("2028-05-30")).toBe(true);

    // 2028 Mid-Autumn is Tue 2028-10-03; National Day Tue 2028-10-10; Constitution Day Mon 2028-12-25
    expect(isTwTradingDay("2028-10-03")).toBe(false);
    expect(isTwTradingDay("2028-10-10")).toBe(false);
    expect(isTwTradingDay("2028-12-25")).toBe(false);

    // 2028 Qingming is Tue 2028-04-04 (same day as Children's Day): Mon 04-03 closed, Wed 04-05 OPEN (202804W1 expiry!)
    expect(isTwTradingDay("2028-04-03")).toBe(false);
    expect(isTwTradingDay("2028-04-04")).toBe(false);
    expect(isTwTradingDay("2028-04-05")).toBe(true);
    expect(taifexExpiry("202804W1")).toBe("2028-04-05");

    // 2032 Qingming Sun 2032-04-04 -> Fri 04-02 & Mon 04-05 closed, Tue 04-06 open
    expect(isTwTradingDay("2032-04-02")).toBe(false);
    expect(isTwTradingDay("2032-04-05")).toBe(false);
    expect(isTwTradingDay("2032-04-06")).toBe(true);

    // 2029 Lunar New Year's Day is Tue 2029-02-13; 2030 LNY Sun 2030-02-03 (29-day Mo12: Wed 2030-01-30 Mo12 27 closed!)
    expect(isTwTradingDay("2029-02-13")).toBe(false);
    expect(isTwTradingDay("2030-01-30")).toBe(false);
    expect(isTwTradingDay("2030-02-04")).toBe(false);
    expect(isTwTradingDay("2030-02-07")).toBe(false);
    expect(taifexExpiry("202902W2")).toBe("2029-02-19");

    // 2027 statutory & 2028-01-01 Saturday cross-year make-up on Fri 2027-12-31
    expect(isTwTradingDay("2027-09-28")).toBe(false);
    expect(isTwTradingDay("2027-10-25")).toBe(false);
    expect(isTwTradingDay("2027-12-31")).toBe(false);
    expect(taifexExpiry("202712F5")).toBe("2028-01-03");
    expect(taifexExpiry("202712", "TGO")).toBe("2027-12-28");
  });
});
