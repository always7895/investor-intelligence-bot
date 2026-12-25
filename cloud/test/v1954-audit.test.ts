import { describe, expect, it } from "vitest";
import { replyText } from "../src/line-messages";
import { trackRecordMessages } from "../src/v213/card-extras";
import { earningsBeforeExpiry, taifexExpiry } from "../src/v213/earnings-note";
import { buildLiveGlobalCompanyMessages, parseFundamentals, scoreEdgeSerenity } from "../src/v213/global-live";
import { liveSignals } from "../src/v213/live-signals";
import { v342MacroLineAnswer } from "../src/v213/macro-products";
import { fnv1a32 } from "../src/v213/shared-kit";
import { v342QueryKind, v342SecLineAnswer } from "../src/v213/v342-sec-growth";
import { buildBottleneckTopicMessages, buildTop20UxBubbles, companyShardOf } from "../src/v213/v352-ux";
import { lineWorld, vmTop } from "./test-harness";

describe("v19.5.4 Worker full-feature and slimming audit", () => {
  it("supports V213_LINE_PRESENTATION=text on macro and company routes plus simplified macro commands", async () => {
    const w = await lineWorld();
    const macroEnv = { ...w.env, V213_LINE_PRESENTATION: "text" };
    const r = await v342MacroLineAnswer(macroEnv, { normalized: "宏观产业 卡片 ai_compute_asic" });
    expect(Array.isArray(r)).toBe(true);
    expect(r[0].type).toBe("text");
    expect(r[0].text).not.toMatch(/\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z/);

    const r2 = await v342MacroLineAnswer(w.env, { normalized: "macro text" });
    expect(Array.isArray(r2) && r2[0].type === "text").toBe(true);
  });

  it("recognizes 瓶頸雷達 / 小型瓶頸雷達 and ampersand company names", () => {
    expect(v342QueryKind({ normalized: "瓶頸雷達" })).toMatchObject({ kind: "radar" });
    expect(v342QueryKind({ normalized: "小型瓶頸雷達" })).toMatchObject({ kind: "radar" });
    expect(v342QueryKind({ normalized: "小型股与瓶颈股雷达" })).toMatchObject({ kind: "radar" });
    expect(v342QueryKind({ normalized: "個股 AT&T" })).toMatchObject({ kind: "company", ticker: "AT&T" });
    expect(v342QueryKind({ normalized: "AT&T 詳情" })).toMatchObject({ kind: "company", ticker: "AT&T" });
    expect(v342QueryKind({ normalized: "查 AT&T" })).toMatchObject({ kind: "company", ticker: "AT&T" });
  });

  it("keeps non-SEC global Top5 leaders without fabricating 0.0% YoY or crashing on empty ind", async () => {
    expect(companyShardOf("NVDA", 5)).toBe((fnv1a32("NVDA") >>> 16) % 5);
    const vm: any = await vmTop();
    vm.gt20 = {
      v: 1,
      asof: "2026-12-24",
      cov: [10000, 3000, 7000, 100, 50],
      mkts: { TW: 1, US: 1 },
      names: { "2330.TW": "台積電" },
      rows: [
        [1, "2330.TW", "TW", null, "BOTTLENECK_THESIS", "NONE", "COMMERCIAL_VALIDATION", ""],
        [2, vm.rows[0].ticker, "US", 0.55, "BOTTLENECK_THESIS", "NONE", "COMMERCIAL_VALIDATION", "半導體"],
      ],
    };
    const bubbles = buildTop20UxBubbles(vm, {
      globalDeep: { "2330.TW": { nm: "台積電", mkt: "TW" } },
    });
    const text = JSON.stringify(bubbles);
    expect(text).toContain("2330.TW");
    expect(text).toContain("細分產業");
    expect(text).not.toContain("營收年增 0.0%");
    expect(text).toContain(vm.rows[0].ticker);
  });

  it("only shows HBM copper escape button when HBM is requested, not on 記憶體/DRAM", () => {
    const dram = JSON.stringify(buildBottleneckTopicMessages("memory", null, false, "記憶體"));
    expect(dram).not.toContain("個股 HBM");
    const hbm = JSON.stringify(buildBottleneckTopicMessages("memory", null, false, "HBM"));
    expect(hbm).toContain("個股 HBM");
  });

  it("guards earningsBeforeExpiry on empty expiry and rolls TW holidays in taifexExpiry including TGO", () => {
    expect(earningsBeforeExpiry(["2027-01-15", 0], "")).toBeNull();
    expect(taifexExpiry("202612F4")).toBe("2026-12-28"); // 2026-12-25 is a TW holiday
    expect(taifexExpiry("202612", "TGO")).toBe("2026-12-29");
    expect(taifexExpiry("202602", "TGO")).toBe("2026-02-24"); // 2026-02-27 is TW 228 holiday -> 26, 25, 24
  });

  it("fixes PTX archetype classification, liveSignals flags/turnaround, synthetic GM gmc, and P/E cap", () => {
    const scored = scoreEdgeSerenity({
      symbol: "IND.T",
      omBasis: "PTX",
      sector: "Industrials",
      industry: "Electrical Equipment",
      revenue: [100, 140],
      operatingIncome: [10, 20],
      netIncome: 0.1,
      fcf: 0.1,
      sharesYoY: 0.01,
    });
    expect(scored.serenityArchetype).not.toBe("FINANCIAL_EXCHANGE_INFRA");

    const sig = liveSignals(
      { revYoy: 0.35, omBasis: "OP", gmc: 0.05, fcfm: 0.1 },
      { opMargin: 0.05, marginDelta: 0.1 },
      ["SYNTHETIC_GM_VOIDED", "MA_INORGANIC_DISCOUNT", "NON_OPERATING_INTEREST_WINDFALL", "CASHFLOW_FLOAT_ANOMALY", "UNSPONSORED_SECONDARY_LISTING"],
    );
    expect(sig.good).toContain("OPERATING_LEVERAGE_CONFIRMED");
    expect(sig.good).not.toContain("GROSS_MARGIN_EXPANDING");
    expect(sig.bad).toEqual(expect.arrayContaining([
      "MA_INORGANIC_DISCOUNT", "NON_OPERATING_INTEREST_WINDFALL", "CASHFLOW_FLOAT_ANOMALY", "UNSPONSORED_SECONDARY_LISTING",
    ]));

    // Synthetic GM voids gmc in parseFundamentals and non-current deferred revenue is read
    const fin = parseFundamentals({
      timeseries: {
        result: [
          { meta: { type: ["annualTotalRevenue"] }, annualTotalRevenue: [{ asOfDate: "2024-12-31", currencyCode: "USD", reportedValue: { raw: 100 } }, { asOfDate: "2025-12-31", currencyCode: "USD", reportedValue: { raw: 150 } }] },
          { meta: { type: ["annualGrossProfit"] }, annualGrossProfit: [{ asOfDate: "2024-12-31", currencyCode: "USD", reportedValue: { raw: 100 } }, { asOfDate: "2025-12-31", currencyCode: "USD", reportedValue: { raw: 150 } }] },
          { meta: { type: ["annualNonCurrentDeferredRevenue"] }, annualNonCurrentDeferredRevenue: [{ asOfDate: "2024-12-31", currencyCode: "USD", reportedValue: { raw: 20 } }, { asOfDate: "2025-12-31", currencyCode: "USD", reportedValue: { raw: 30 } }] },
        ],
      },
    }, 100, "USD", "TEST");
    expect(fin?.gm).toBeNull();
    expect(fin?.gmc).toBeNull();
    expect(fin?.clr).toBeCloseTo(0.2);

    // Extreme P/E >= 1000 is capped in buildLiveGlobalCompanyMessages
    const msgs = buildLiveGlobalCompanyMessages({
      sym: "TINY", name: "Tiny Inc", ccy: "USD", exch: "NASDAQ", px: 100, date: "2026-12-24",
      d1: 0.01, r6: 0.1, r1: 0.2, r2: 0.15, hi52: 120, lo52: 80, hv20: 0.3, hv60: 0.3,
      fin: { mcap: 5_000_000_000, ni: 1_000_000, ttm: true, ccy: "USD", asOf: "2026-09-30", asOfKind: "Q" },
    });
    expect(JSON.stringify(msgs)).toContain("大於 1000x");
  });

  it("formats zero bias neutrally in trackRecordMessages and decodes HTML entities in replyText", async () => {
    const tr = trackRecordMessages({
      since: "2026-01-01", d: "2026-12-24",
      rows: [{ h: "3M", n: 5, status: "初步", avg: 10, bench: 5, win: 80 }],
      p12: { n: 10, status: "初步", mae: 4.2, bias: 0 },
    }, true);
    expect(tr[0].text).toContain("整體無明顯偏誤");
    expect(tr[0].text).not.toContain("低估 0");

    let sent = "";
    await replyText({
      LINE_CHANNEL_ACCESS_TOKEN: "t",
      LINE_REPLY_FETCH: async (_u: any, o: any) => { sent = String(o.body); return new Response("{}", { status: 200 }); },
    }, "tok", "A&#38;B&#x27;s");
    expect(sent).toContain("A&B's");
  });
});
