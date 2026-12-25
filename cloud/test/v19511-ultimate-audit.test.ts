import { describe, expect, it } from "vitest";
import { liveEstimate, parseFundamentals, serenityQuickScreen } from "../src/v213/global-live";
import { bsPriceDelta, ideaCards, impliedVol, normCdf } from "../src/v213/option-ideas";
import {
  adrNote,
  bsPriceDelta as opBsPriceDelta,
  buildCoveredCallMessages,
  impliedVol as opImpliedVol,
  manualOptionQuoteAnswer,
} from "../src/v213/options-products";
import { buildTop20UxBubbles, gt20Text } from "../src/v213/v352-ux";

const tsRow = (d: string, v: number, c = "USD") => ({ asOfDate: d, reportedValue: { raw: v }, currencyCode: c });

describe("v19.5.11 full-stack adversarial audit", () => {
  it("computes same-period fcfNi/ownerFcfNi and emits dual JPM credit & earnings quality red flags without \\d+x on moat line", () => {
    const fin = parseFundamentals(
      {
        timeseries: {
          result: [
            { meta: { type: ["quarterlyTotalRevenue"] }, quarterlyTotalRevenue: [tsRow("2025-12-31", 100), tsRow("2026-03-31", 110), tsRow("2026-06-30", 120), tsRow("2026-09-30", 130)] },
            { meta: { type: ["annualTotalRevenue"] }, annualTotalRevenue: [tsRow("2024-12-31", 320), tsRow("2025-12-31", 400)] },
            { meta: { type: ["quarterlyOperatingIncome"] }, quarterlyOperatingIncome: [tsRow("2025-12-31", 10), tsRow("2026-03-31", 10), tsRow("2026-06-30", 10), tsRow("2026-09-30", 10)] },
            { meta: { type: ["quarterlyNetIncome"] }, quarterlyNetIncome: [tsRow("2025-12-31", 8), tsRow("2026-03-31", 8), tsRow("2026-06-30", 8), tsRow("2026-09-30", 8)] },
            { meta: { type: ["quarterlyFreeCashFlow"] }, quarterlyFreeCashFlow: [tsRow("2025-12-31", -5), tsRow("2026-03-31", -5), tsRow("2026-06-30", -5), tsRow("2026-09-30", -5)] },
            { meta: { type: ["quarterlyStockBasedCompensation"] }, quarterlyStockBasedCompensation: [tsRow("2025-12-31", 3), tsRow("2026-03-31", 3), tsRow("2026-06-30", 3), tsRow("2026-09-30", 3)] },
            { meta: { type: ["quarterlyTotalDebt"] }, quarterlyTotalDebt: [tsRow("2026-09-30", 300)] },
            { meta: { type: ["quarterlyCashAndCashEquivalents"] }, quarterlyCashAndCashEquivalents: [tsRow("2026-09-30", 50)] },
            { meta: { type: ["quarterlyStockholdersEquity"] }, quarterlyStockholdersEquity: [tsRow("2026-09-30", 150)] },
            { meta: { type: ["quarterlyTotalAssets"] }, quarterlyTotalAssets: [tsRow("2026-09-30", 500)] },
          ],
        },
      },
      10,
      "USD",
      "LEVG",
      1000,
    );
    expect(fin?.fcfNi).toBeCloseTo(-20 / 32, 4);
    expect(fin?.ownerFcfNi).toBeCloseTo(-32 / 32, 4);
    const scr = serenityQuickScreen({ sym: "LEVG", px: 10, ccy: "USD", fin, edge: {} });
    const moatLine = scr.lines.find((l) => l.startsWith("巴菲特護城河：")) ?? "";
    const cashLine = scr.lines.find((l) => l.startsWith("現金轉換：")) ?? "";
    expect(moatLine).not.toMatch(/\d+x/i);
    expect(cashLine).toContain("（扣 SBC -1.00x）");
    expect(scr.signals?.bad).toContain("淨負債逾 3 倍 EBIT（槓桿偏高）");
    expect(scr.signals?.bad).toContain("帳面獲利未轉為自由現金流");
  });

  it("bridges non-US 104w P/S history via audited annuals, caps loss-making multiple expansion, and compresses expensive fallbacks", () => {
    const startMs = Date.parse("2024-12-27T00:00:00Z");
    const closesW = Array.from({ length: 104 }, (_, i) => [
      new Date(startMs + i * 7 * 864e5).toISOString().slice(0, 10),
      100,
    ]);
    const qr = [
      { d: "2025-03-31", v: 25 }, { d: "2025-06-30", v: 30 }, { d: "2025-09-30", v: 35 },
      { d: "2025-12-31", v: 40 }, { d: "2026-03-31", v: 45 }, { d: "2026-06-30", v: 50 }, { d: "2026-09-30", v: 55 },
    ];
    const baseEq = {
      sym: "440110.KQ",
      px: 100,
      ccy: "KRW",
      date: "2026-12-24",
      hv60: 0.45,
      closesW,
      fin: {
        ccy: "KRW",
        asOf: "2026-09-30",
        ttm: true,
        revTtm: 190,
        revYoy: 0.4,
        sharesYoy: 0,
        qr,
        arRows: [{ d: "2024-12-31", v: 40 }, { d: "2025-12-31", v: 130 }],
      },
    };
    const estLoss = liveEstimate({ ...baseEq, fin: { ...baseEq.fin, ni: -10 } });
    const estProf = liveEstimate({ ...baseEq, fin: { ...baseEq.fin, ni: 20 } });
    expect(estLoss.pB).toBe("A");
    expect(estLoss.p12!).toBeLessThanOrEqual(40.1);
    expect(estProf.p12!).toBeGreaterThan(estLoss.p12!);
  });

  it("renders Buffett safety-margin P/E chips on Top20 list rows and text output including PE>1000x", () => {
    const vm: any = {
      generated_at: "2026-12-25T14:00:00Z",
      coverage: { screened_symbol_count: 80, sec_listing_identity_count: 80, latest_annual_filed_at: "2026-02-20", sec_annual_retrieved_at: "2026-12-25T00:00:00Z" },
      rows: [],
      gt20: {
        asof: "2026-12-25",
        cov: [10000, 0, 0, 500, 100],
        mkts: { US: 2, KR: 1, TW: 1 },
        names: { AAA: "甲公司", BBB: "乙公司", "440110.KQ": "FADU", "6446.TW": "藥華藥" },
        rows: [
          [1, "AAA", "US", 0.6, "BOTTLENECK_THESIS", "HARDWARE_SUPPLY_BOTTLENECK", null, "半導體"],
          [2, "BBB", "US", 0.5, "BOTTLENECK_THESIS", "HARDWARE_SUPPLY_BOTTLENECK", null, "半導體"],
          [3, "440110.KQ", "KR", 0.9, "BOTTLENECK_THESIS", "HARDWARE_SUPPLY_BOTTLENECK", null, "儲存"],
          [4, "6446.TW", "TW", 0.4, "BOTTLENECK_THESIS", "BIOTECH_PHARMA_MEDTECH", null, "生技"],
        ],
      },
      x: {
        AAA: { p12: 50, pe: 25.4 },
        BBB: { p12: 40, pe: 112.6 },
        "440110.KQ": { p12: 30, pe: null, peR: "近四季虧損" },
        "6446.TW": { p12: 20, pe: null, peR: "近四季獲利接近零" },
      },
    };
    const txt = gt20Text(vm)[0]!.text;
    expect(txt).toContain("｜PE 25.4倍");
    expect(txt).toContain("｜PE 113倍（高估值）");
    expect(txt).toContain("｜近四季淨損");
    expect(txt).toContain("｜PE>1000倍（高估值）");
    const bubblesJson = JSON.stringify(buildTop20UxBubbles(vm, {}));
    expect(bubblesJson).toContain("PE>1000倍（高估值）");
  });

  it("maintains unidirectional math export DAG and adds JPM desk IV/Skew/PoP/3-bound manual calc/ADR basis", () => {
    expect(opBsPriceDelta).toBe(bsPriceDelta);
    expect(opImpliedVol).toBe(impliedVol);
    expect(normCdf(0)).toBeCloseTo(0.5, 6);

    // Idea cards: vol pricing without mentioning 財報 when notes is empty; R/R & BSM PoP on bull call spread
    const quote = {
      spot: 100,
      expiry: "2027-01-15",
      dte: 30,
      quote_basis: "delayed",
      historical_volatility: { hv20: 0.30, hv60: 0.32, source_url: "https://example.com", asof_date: "2026-12-24" },
      strategies: {
        protective_put: { put: [90, 1.8, 2.0, 1.9, 0.20] },
        bull_call_spread: { buy: [105, 2.8, 3.0, 2.9, 0.35], sell: [115, 0.9, 1.1, 1.0, 0.15] },
      },
    };
    const fmt = { money: (v: number) => `$${v.toFixed(2)}`, quote: () => "Q", percent: (v: number) => `${(v * 100).toFixed(1)}%` };
    const cards = ideaCards(quote, fmt, []);
    const dump = JSON.stringify(cards);
    expect(dump).toContain("Put IV");
    expect(dump).toContain("IV/HV20");
    expect(dump).toContain("最大賺賠比");
    expect(dump).toContain("風險中立損平機率");
    expect(dump).toContain("部分對沖 Vega");
    expect(dump).not.toContain("財報");

    // Manual calc 3 bounds: valid BSM IV/Delta, below zero-vol floor, below intrinsic
    const valid = manualOptionQuoteAnswer("期權試算 ticker=NVDA type=call spot=100 strike=110 bid=2.50 ask=2.80 dte=30 currency=USD")!;
    expect(valid).toContain("BSM 估算：Mid IV");
    expect(valid).toContain("近似 Delta");
    const belowIntr = manualOptionQuoteAnswer("期權試算 ticker=NVDA type=call spot=100 strike=90 bid=5.00 ask=6.00 dte=30 currency=USD")!;
    expect(belowIntr).toContain("中價低於內含價值");
    const wide = manualOptionQuoteAnswer("期權試算 ticker=NVDA type=call spot=100 strike=110 bid=0 ask=4.00 dte=30 currency=USD")!;
    expect(wide).toContain("價差過寬，IV／Delta 具顯著不確定性");

    // ADR basis risk warning
    expect(adrNote({ name_zh: "台積電", listing: "2330.TW", adr: "TSM", ratio: 5 })).toContain("匯率及溢折價基差風險");

    // Collar Put rk + Put-Call IV Skew
    const collarMsgs = buildCoveredCallMessages(
      {
        ticker: "NVDA",
        strategy: "COVERED_CALL",
        currency: "USD",
        multiplier: 100,
        quote_basis: "delayed",
        expiry: "2027-01-15",
        dte: 30,
        spot: 100,
        source: "Yahoo Finance option chain (unofficial, delayed)",
        provenance: "https://finance.yahoo.com/quote/NVDA/options",
        provider_id: "yahoo_finance_option_chain",
        jurisdiction: "US",
        venue: "US_LISTED_OPTIONS",
        instrument_kind: "equity_option",
        publication_scope: "public_line_quote",
        timestamp: "2026-12-25T10:00:00Z",
        suggestions: [],
        strategies: {
          collar: {
            put: { strike: 90, bid: 2.0, ask: 2.2, limit_price: 2.1, delta: 0.2, delta_basis: "QUOTE_IMPLIED" },
            items: [{
              call: { strike: 110, bid: 1.8, ask: 2.0, limit_price: 1.9, delta: 0.22, delta_basis: "QUOTE_IMPLIED" },
              net_premium_per_share: -0.2,
              max_loss_per_share: 10.2,
              max_gain_per_share: 9.8,
              break_even: 100.2,
              worst_case_net_per_share: -0.4,
            }],
          },
        },
      },
      "每月期權",
    );
    const colDump = JSON.stringify(collarMsgs);
    expect(colDump).toContain("Put-Call IV Skew");
  });
});
