import { describe, expect, it } from "vitest";
import { buildLiveGlobalCompanyMessages, parseFundamentals, parseRssNews } from "../src/v213/global-live";
import { noEventText, withEvents } from "../src/v213/card-extras";
import { buildMacroTop5OverviewFlex } from "../src/v213/macro-products";

const tsRow = (d: string, v: number, c = "EUR") => ({ asOfDate: d, reportedValue: { raw: v }, currencyCode: c });

describe("v19.5.12 semi-annual trailing TTM & global multi-source intelligence", () => {
  it("upgrades European semi-annual reporters (SOI.PA) from stale FY 2026-03-31 to fresh H1 TTM 2026-09-30", () => {
    const fin = parseFundamentals(
      {
        timeseries: {
          result: [
            { meta: { type: ["annualTotalRevenue"] }, annualTotalRevenue: [tsRow("2025-03-31", 890851000), tsRow("2026-03-31", 592319000)] },
            { meta: { type: ["annualCostOfRevenue"] }, annualCostOfRevenue: [tsRow("2026-03-31", 495904000)] },
            { meta: { type: ["annualGrossProfit"] }, annualGrossProfit: [tsRow("2026-03-31", 96415000)] },
            { meta: { type: ["annualOperatingIncome"] }, annualOperatingIncome: [tsRow("2026-03-31", -19846000)] },
            { meta: { type: ["annualNetIncome"] }, annualNetIncome: [tsRow("2026-03-31", -220023000)] },
            { meta: { type: ["annualFreeCashFlow"] }, annualFreeCashFlow: [tsRow("2026-03-31", 74289000)] },
            { meta: { type: ["trailingOperatingRevenue"] }, trailingOperatingRevenue: [tsRow("2026-09-30", 678273000)] },
            { meta: { type: ["trailingGrossProfit"] }, trailingGrossProfit: [tsRow("2026-09-30", 143977000)] },
            { meta: { type: ["trailingOperatingIncome"] }, trailingOperatingIncome: [tsRow("2026-09-30", 685000)] },
            { meta: { type: ["trailingNetIncome"] }, trailingNetIncome: [tsRow("2026-09-30", -197849000)] },
            { meta: { type: ["trailingFreeCashFlow"] }, trailingFreeCashFlow: [tsRow("2026-09-30", 350644000)] },
            { meta: { type: ["trailingOperatingCashFlow"] }, trailingOperatingCashFlow: [tsRow("2026-09-30", 451479000)] },
            { meta: { type: ["quarterlyCashAndCashEquivalents"] }, quarterlyCashAndCashEquivalents: [tsRow("2026-09-30", 1243182000)] },
            { meta: { type: ["quarterlyTotalDebt"] }, quarterlyTotalDebt: [tsRow("2026-09-30", 1087818000)] },
            { meta: { type: ["quarterlyStockholdersEquity"] }, quarterlyStockholdersEquity: [tsRow("2026-09-30", 1303737000)] },
            { meta: { type: ["quarterlyTotalAssets"] }, quarterlyTotalAssets: [tsRow("2026-09-30", 2889631000)] },
          ],
        },
      },
      110.1,
      "EUR",
      "SOI.PA",
      3940000000,
    );
    expect(fin?.asOf).toBe("2026-09-30");
    expect(fin?.asOfKind).toBe("H");
    expect(fin?.revBasis).toBe("H");
    expect(fin?.revTtm).toBe(678273000);
    expect(fin?.revYoy).toBeCloseTo(678273000 / 592319000 - 1, 4);
    expect(fin?.gm).toBeCloseTo(143977000 / 678273000, 4);
    expect(fin?.om).toBeCloseTo(685000 / 678273000, 4);
    expect(fin?.fcfm).toBeCloseTo(350644000 / 678273000, 4);

    const msgs = buildLiveGlobalCompanyMessages({
      sym: "SOI.PA",
      name: "SOITEC",
      px: 110.1,
      ccy: "EUR",
      date: "2026-12-24",
      exch: "Paris",
      d1: 0.032,
      r6: -0.019,
      r1: 3.8,
      r2: 0.136,
      lo52: 22.95,
      hi52: 192.2,
      hv20: 0.707,
      hv60: 0.971,
      fin,
      edge: { macro: { riskFreeRate: 0.0433, y10: 0.0458, vix: 14.8, volRegime: "calm" } },
      news: [{ d: "2026-12-20", t: "Soitec H1 FY27 photonics revenue surges", src: "Reuters" }],
    });
    const txt = JSON.stringify(msgs);
    expect(txt).toContain("最新半年報 TTM 期末 2026-09-30");
    expect(txt).toContain("半年報 TTM 較上財年");
    expect(txt).toContain("10Y 美債 4.58%");
    expect(txt).toContain("最新官方公告與全球新聞（多源即時）");
    expect(txt).toContain("不影響量化檢核");
    expect(txt).not.toContain("分數");
    expect(txt).toContain("Reuters");
  });

  it("isolates semi-annual trailing TTM from stale 2025 quarterly data (prevents cross-period mixing)", () => {
    const fin = parseFundamentals(
      {
        timeseries: {
          result: [
            { meta: { type: ["annualTotalRevenue"] }, annualTotalRevenue: [tsRow("2025-12-31", 1000)] },
            { meta: { type: ["annualOperatingIncome"] }, annualOperatingIncome: [tsRow("2025-12-31", 100)] },
            { meta: { type: ["quarterlyTotalRevenue"] }, quarterlyTotalRevenue: [tsRow("2025-03-31", 250), tsRow("2025-06-30", 250), tsRow("2025-09-30", 250), tsRow("2025-12-31", 250)] },
            { meta: { type: ["quarterlyOperatingIncome"] }, quarterlyOperatingIncome: [tsRow("2025-03-31", 25), tsRow("2025-06-30", 25), tsRow("2025-09-30", 25), tsRow("2025-12-31", 25)] },
            { meta: { type: ["quarterlyFreeCashFlow"] }, quarterlyFreeCashFlow: [tsRow("2025-03-31", 200), tsRow("2025-06-30", 200), tsRow("2025-09-30", 200), tsRow("2025-12-31", 200)] },
            { meta: { type: ["trailingTotalRevenue"] }, trailingTotalRevenue: [tsRow("2026-06-30", 1100)] },
            { meta: { type: ["trailingOperatingIncome"] }, trailingOperatingIncome: [tsRow("2026-06-30", -55)] },
            { meta: { type: ["trailingFreeCashFlow"] }, trailingFreeCashFlow: [tsRow("2026-06-30", -110)] },
          ],
        },
      },
      10,
      "EUR",
      "FFARMS.CO",
    );
    expect(fin?.asOf).toBe("2026-06-30");
    expect(fin?.asOfKind).toBe("H");
    expect(fin?.om).toBeCloseTo(-0.05, 4);
    expect(fin?.fcfm).toBeCloseTo(-0.1, 4);
    expect(fin?.revTtm).toBe(1100);
    expect(fin?.gm).toBeNull();
    expect(fin?.gmTtm).toBe(false);
  });

  it("parses Google News RSS XML cleanly, filters denylist & SEO quote pages, and maps TDNET/HKEX/ASX notices", () => {
    const xml = `<rss><channel>
      <item><title>Soitec Rides on AI &amp; Photonics Demand - Nasdaq</title><pubDate>Fri, 18 Dec 2026 14:30:00 GMT</pubDate><source url="https://nasdaq.com">Nasdaq</source></item>
      <item><title>Broker Raises Price Target on Soitec - MarketWatch</title><pubDate>Fri, 18 Dec 2026 14:00:00 GMT</pubDate><source url="https://mw.com">MarketWatch</source></item>
      <item><title>Soitec (SOI.PA) Stock Price, News, Quote &amp; History - Yahoo</title><pubDate>Fri, 18 Dec 2026 13:00:00 GMT</pubDate><source url="https://yh.com">Yahoo</source></item>
    </channel></rss>`;
    const items = parseRssNews(xml);
    expect(items).toEqual([{ d: "2026-12-18", t: "Soitec Rides on AI & Photonics Demand", src: "Nasdaq" }]);
    expect(noEventText("8035.T", {})).toBe("近 30 日未收到公告（來源：日本東證 TDnet）");
    expect(noEventText("0700.HK", {})).toBe("近 30 日未收到公告（來源：香港聯交所）");
    expect(noEventText("LYC.AX", {})).toBe("近 30 日未收到公告（來源：澳洲 ASX）");
    const evs = withEvents([], { ev: [["2026-12-20", "+", "買回自家股票", "TDNET", "https://www.release.tdnet.info/a.pdf"]] });
    expect(evs[0]?.src).toBe("來源：日本東證 TDnet 2026-12-20");
  });

  it("renders FRED macro indicators cleanly inside Macro TOP5 Overview", () => {
    const overview = {
      title: "TOP5產業總覽",
      generated_at: "2026-12-26T00:00:00Z",
      horizon: "12-36M",
      industries: [
        {
          rank: 1,
          industry_id: "ai_compute_asic",
          industry_name: "AI 算力晶片 (AI Compute)",
          current_state: "強",
          outlook_12_36m: "持續擴張",
          growth: { rate_pct: 94.5, units: "% YoY", period: "2026 Q3", type: "actual", publisher: "SEC", date: "2026-11-15", source_id: "sec-xbrl-frames-revenue", url: "https://data.sec.gov/x" },
          demand_drivers: ["雲端資本支出"],
          supply_constraint_chokepoint: "先進封裝產能",
          pricing: "定價強",
          value_chain_position: "上游核心",
          beneficiaries_key_suppliers: ["NVDA"],
          catalysts: { m6: "財報", y1: "擴產", y2: "新架構" },
          risks_lifecycle: "週期觀察",
          opportunity_score: 95,
          confidence: { data_completeness: 100, source_independence: 100, verification_status: "OFFICIAL_DATA_COMPUTED" },
        },
      ],
    };
    const msgs = buildMacroTop5OverviewFlex(overview, undefined, [
      ["美債殖利率（2026-12-24）", "2Y 4.85%｜10Y 5.04%｜30Y 5.43%｜10Y−2Y 19 bp", "聯準會 FRED（2026-12-24）：高收益債利差 3.12%（信用寬鬆）｜美半導體工業生產 YoY +14.2%"],
    ]);
    expect(JSON.stringify(msgs)).toContain("高收益債利差 3.12%（信用寬鬆）");
  });
});
