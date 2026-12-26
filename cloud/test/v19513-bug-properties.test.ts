import { describe, expect, it } from "vitest";
import denylist from "../../config/denylist-v1.json";
import { buildLiveGlobalCompanyMessages, parseFundamentals, parseRssNews } from "../src/v213/global-live";
import { formatFredLine } from "../src/v213/macro-products";
import { noEventText } from "../src/v213/card-extras";
import { isTwTradingDay, taifexExpiry } from "../src/v213/earnings-note";

const tsRow = (d: string, v: number, c = "EUR") => ({ asOfDate: d, reportedValue: { raw: v }, currencyCode: c });

describe("v19.5.13 historical bug property tests & formal invariants", () => {
  it("P1 (CE-4): formatFredLine enforces strict finite bounds, valid calendar dates, and regime thresholds", () => {
    for (const bad of [null, undefined, [], 123, "fred", true, {}]) {
      expect(formatFredLine(bad)).toBeNull();
    }
    for (const badHy of [0, -0.01, -5, 50, 50.01, 999, NaN, Infinity, -Infinity]) {
      expect(formatFredLine({ hy_oas: badHy, hy_date: "2026-12-23" })).toBeNull();
    }
    for (const badIp of [-100.01, -500, 500.01, 9999, NaN, Infinity, -Infinity]) {
      expect(formatFredLine({ semi_ip_yoy: badIp, semi_ip_date: "2026-11-01" })).toBeNull();
    }
    for (const badDay of ["2026-02-30", "2026-13-01", "2026-00-10", "", 20261223, null, undefined]) {
      expect(formatFredLine({ hy_oas: 3.55, hy_date: badDay })).toBeNull();
      expect(formatFredLine({ semi_ip_yoy: 13.1, semi_ip_date: badDay })).toBeNull();
    }
    expect(formatFredLine({ hy_oas: 3.49, hy_date: "2026-12-23" })).toBe("高收益債利差 3.49%（信用寬鬆，2026-12-23）");
    expect(formatFredLine({ hy_oas: 3.5, hy_date: "2026-12-23" })).toBe("高收益債利差 3.50%（中性，2026-12-23）");
    expect(formatFredLine({ hy_oas: 5.0, hy_date: "2026-12-23" })).toBe("高收益債利差 5.00%（中性，2026-12-23）");
    expect(formatFredLine({ hy_oas: 5.01, hy_date: "2026-12-23" })).toBe("高收益債利差 5.01%（信用緊縮警訊，2026-12-23）");
    expect(formatFredLine({ semi_ip_yoy: -100, semi_ip_date: "2026-11-01" })).toBe("美半導體工業生產 YoY -100.0%（2026-11）");
    expect(formatFredLine({ semi_ip_yoy: 500, semi_ip_date: "2026-11-01" })).toBe("美半導體工業生產 YoY +500.0%（2026-11）");
    expect(formatFredLine({ hy_oas: 3.55, hy_date: "2026-12-23", semi_ip_yoy: 13.1, semi_ip_date: "2026-11-01" }))
      .toBe("高收益債利差 3.55%（中性，2026-12-23）｜美半導體工業生產 YoY +13.1%（2026-11）");
  });

  it("P2: parseRssNews & buildLiveGlobalCompanyMessages achieve 100% denylist-v1.json closure", () => {
    const denySamples = [
      "Company gets high Score from analyst",
      "Bank raises Price Target to 500",
      "New Target Price announced",
      "機構調高目標價至 800 元",
      "公司獲得量化分數 95",
      "綜合評分領先同業",
      "打造絕對 Monopoly 護城河",
      "EPS 情境分析報告",
      "2Y CAGR 突破 50%",
      "Soitec (SOI.PA) Stock Price, News, Quote & History",
    ];
    const xml = `<rss><channel>${denySamples.map((t, i) => `<item><title>${t} - Media${i}</title><pubDate>Fri, 18 Dec 2026 14:00:00 GMT</pubDate><source>Media${i}</source></item>`).join("")}<item><title>Soitec expands wafer capacity in France - Reuters</title><pubDate>Fri, 18 Dec 2026 14:00:00 GMT</pubDate><source>Reuters</source></item></channel></rss>`;
    const parsed = parseRssNews(xml);
    expect(parsed).toHaveLength(1);
    expect(parsed[0]?.src).toBe("Reuters");
    const msgs = buildLiveGlobalCompanyMessages({
      sym: "SOI.PA", name: "SOITEC", px: 110.1, ccy: "EUR", date: "2026-12-24", exch: "Paris",
      d1: 0.03, r6: 0, r1: 1, r2: 0.1, lo52: 20, hi52: 190, hv20: 0.5, hv60: 0.6,
      fin: null, edge: null, news: parsed,
    });
    const out = JSON.stringify(msgs);
    for (const pat of denylist.words) {
      expect(new RegExp(pat, "i").test(out)).toBe(false);
    }
  });

  it("P3: parseFundamentals semi-annual useTr strictly isolates flow ratios across 30 randomized companies", () => {
    let seed = 19513;
    const next = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
    for (let i = 0; i < 30; i++) {
      const fyRev = 500 + next() * 1000;
      const trRev = 600 + next() * 1000;
      const trOp = (next() - 0.5) * 400;
      const trFcf = (next() - 0.5) * 300;
      const hasTrGp = i % 2 === 0;
      const fin = parseFundamentals(
        {
          timeseries: {
            result: [
              { meta: { type: ["annualTotalRevenue"] }, annualTotalRevenue: [tsRow("2025-12-31", fyRev)] },
              { meta: { type: ["annualGrossProfit"] }, annualGrossProfit: [tsRow("2025-12-31", fyRev * 0.45)] },
              { meta: { type: ["annualCostOfRevenue"] }, annualCostOfRevenue: [tsRow("2025-12-31", fyRev * 0.55)] },
              { meta: { type: ["quarterlyTotalRevenue"] }, quarterlyTotalRevenue: [tsRow("2025-03-31", 100), tsRow("2025-06-30", 100), tsRow("2025-09-30", 100), tsRow("2025-12-31", 100)] },
              { meta: { type: ["quarterlyOperatingIncome"] }, quarterlyOperatingIncome: [tsRow("2025-03-31", 40), tsRow("2025-06-30", 40), tsRow("2025-09-30", 40), tsRow("2025-12-31", 40)] },
              { meta: { type: ["quarterlyFreeCashFlow"] }, quarterlyFreeCashFlow: [tsRow("2025-03-31", 50), tsRow("2025-06-30", 50), tsRow("2025-09-30", 50), tsRow("2025-12-31", 50)] },
              { meta: { type: ["trailingTotalRevenue"] }, trailingTotalRevenue: [tsRow("2026-06-30", trRev)] },
              { meta: { type: ["trailingOperatingIncome"] }, trailingOperatingIncome: [tsRow("2026-06-30", trOp)] },
              { meta: { type: ["trailingFreeCashFlow"] }, trailingFreeCashFlow: [tsRow("2026-06-30", trFcf)] },
              ...(hasTrGp ? [{ meta: { type: ["trailingGrossProfit"] }, trailingGrossProfit: [tsRow("2026-06-30", trRev * 0.3)] }] : []),
            ],
          },
        },
        50,
        "EUR",
        `T${i}.PA`,
      );
      expect(fin?.asOf).toBe("2026-06-30");
      expect(fin?.asOfKind).toBe("H");
      expect(fin?.om).toBeCloseTo(trOp / trRev, 5);
      expect(fin?.fcfm).toBeCloseTo(trFcf / trRev, 5);
      expect(fin?.revYoy).toBeCloseTo(trRev / fyRev - 1, 5);
      expect(fin?.revYoyQ).toBeNull();
      if (hasTrGp) {
        expect(fin?.gm).toBeCloseTo(0.3, 5);
        expect(fin?.gmTtm).toBe(true);
      } else {
        expect(fin?.gm).toBeNull();
        expect(fin?.gmTtm).toBe(false);
      }
    }
  });

  it("P4: isTwTradingDay & taifexExpiry always land on valid non-weekend TW trading days", () => {
    for (let y = 2025; y <= 2028; y++) {
      for (let m = 1; m <= 12; m++) {
        const exp = taifexExpiry(`${y}${String(m).padStart(2, "0")}`, "TXO");
        expect(exp).not.toBeNull();
        expect(isTwTradingDay(exp!)).toBe(true);
      }
    }
    for (const sfx of [".TW", ".TWO", ".KS", ".KQ", ".AS", ".T", ".HK", ".AX"]) {
      expect(noEventText(`1234${sfx}`, {})).not.toBe("本市場未接公告來源");
    }
    expect(noEventText("SOI.PA", {})).toBe("本市場未接公告來源");
  });
});
