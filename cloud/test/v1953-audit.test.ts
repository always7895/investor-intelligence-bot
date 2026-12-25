// @ts-nocheck
import { describe, expect, it } from "vitest";
import { assertLineMessages } from "../src/line-messages";
import { isPublicCitationUrl, splitLineText } from "../src/v213/shared-kit";
import { CODE_RE, resolveLookup } from "../src/v213/v348-lookup";
import { nextEarnings, taifexExpiry } from "../src/v213/earnings-note";
import { cleanExtras, signals } from "../src/v213/card-extras";
import { v342QueryKind } from "../src/v213/v342-sec-growth";
import { validateMacroTop5Overview } from "../src/v213/macro-products";
import { bsPriceDelta, manualOptionQuoteAnswer, parseOptionQuote } from "../src/v213/options-products";
import { isCjkName, liveBudget, normalizeSubunitPrice, resolveGlobalSymbol } from "../src/v213/global-live";

describe("v19.5.3 Worker audit regression tests", () => {
  it("isPublicCitationUrl catches malformed percent-encoding without throwing", () => {
    expect(isPublicCitationUrl("https://www.sec.gov/Archives/edgar/data/1/%E0%A4%A")).toBe(false);
    expect(isPublicCitationUrl("https://www.sec.gov/Archives/edgar/data/1/a.htm")).toBe(true);
  });

  it("splitLineText preserves surrogate pairs and strips whitespace-only chunks", () => {
    const emoji = "😀".repeat(2500);
    const chunks = splitLineText(emoji, 1001);
    expect(chunks.length).toBeGreaterThan(1);
    for (const c of chunks) {
      expect(c.trim().length).toBeGreaterThan(0);
      expect(c.charCodeAt(c.length - 1) & 0xfc00).not.toBe(0xd800);
      expect(c.charCodeAt(0) & 0xfc00).not.toBe(0xdc00);
    }
  });

  it("CODE_RE accepts Japanese alphanumeric tickers and explicit lookup bypasses year filter", async () => {
    expect(CODE_RE.test("285A")).toBe(true);
    const rows = [
      { s: "2027.TW", n: "大成鋼", c: "2027", k: "TAIWAN", src: "OFFICIAL" },
      { s: "285A.T", n: "Kioxia", c: "285A", k: "JAPAN", src: "OFFICIAL" },
    ];
    expect(resolveLookup(rows, "2027", false)).toBeNull();
    expect(resolveLookup(rows, "2027", true)?.s).toBe("2027.TW");
    expect(resolveLookup(rows, "285A", false)?.s).toBe("285A.T");
    const fallback = await resolveGlobalSymbol({ V342_GLOBAL_LIVE_ENABLED: "false" }, "285A");
    expect(fallback).toEqual({ choices: ["285A.T"], typed: "285A" });
  });

  it("v342QueryKind strips trailing text/文字 safely without hijacking company names or options", () => {
    expect(v342QueryKind({ normalized: "NVDA text" })).toEqual({ kind: "bare", ticker: "NVDA", text: true });
    expect(v342QueryKind({ normalized: "個股 NVDA文字" })).toEqual({ kind: "company", ticker: "NVDA", text: true });
    expect(v342QueryKind({ normalized: "個股 2027" })).toEqual({ kind: "company", ticker: "2027" });
    expect(v342QueryKind({ normalized: "Open Text" })).toEqual({ kind: "name", ticker: "Open Text" });
    expect(parseOptionQuote("NVDA 期權 text")).toMatchObject({ typed: "NVDA", isText: true });
    const env = { V342_GLOBAL_LIVE_ENABLED: "true", SUBREQ: { n: 0 } };
    const f1 = liveBudget(env, async () => new Response("{}", { status: 200 }));
    expect(liveBudget(env, f1)).toBe(f1);
  });

  it("nextEarnings compares against exchange local date and taifexExpiry rejects month overflow", () => {
    // 2026-12-25T16:30:00Z is 2026-12-26 00:30 Taipei (+8h), so 2026-12-25 12:00 Taipei is already past
    const tsTw = Date.parse("2026-12-25T04:00:00Z") / 1000;
    const nowUtc = Date.parse("2026-12-25T16:30:00Z");
    expect(nextEarnings({ earningsTimestampStart: tsTw, gmtOffSetMilliseconds: 8 * 3600_000, isEarningsDateEstimate: false }, nowUtc)).toBeNull();
    // Same UTC timestamp for US (-5h): local date is still 2026-12-25 (11:30 ET), so 2026-12-25 16:00 ET is still today
    const tsUs = Date.parse("2026-12-25T21:00:00Z") / 1000;
    expect(nextEarnings({ earningsTimestampStart: tsUs, gmtOffSetMilliseconds: -5 * 3600_000, isEarningsDateEstimate: false }, nowUtc)?.[0]).toBe("2026-12-25");
    expect(taifexExpiry("202602W5")).toBeNull();
    expect(taifexExpiry("202603W3")).toBe("2026-03-18");
  });

  it("card-extras rejects whitespace-only text and maps all forensic BAD_NEWS codes", () => {
    const body = { x: { NVDA: { pr: "   ", pe: 15 } } };
    cleanExtras(body);
    expect(body.x.NVDA).toEqual({ pe: 15 });
    const sigs = signals({
      rf: [
        "應計比例偏高須檢視",
        "扣除股權薪酬後自由現金流未轉正",
        "自由現金流大幅流出",
        "循環高點且庫存增速偏高",
        "毛利率過低，營收成長價值已折減",
      ],
    });
    expect(sigs.bad).toHaveLength(5);
  });

  it("assertLineMessages rejects whitespace-only Flex text and oversized action labels", () => {
    expect(() =>
      assertLineMessages([
        {
          type: "flex",
          altText: "ok",
          contents: {
            type: "carousel",
            contents: [
              {
                type: "bubble",
                body: { type: "box", layout: "vertical", contents: [{ type: "text", text: "   " }] },
              },
            ],
          },
        },
      ]),
    ).toThrow(/LINE_FLEX_SCHEMA_INVALID/);
    expect(() =>
      assertLineMessages([
        {
          type: "flex",
          altText: "ok",
          contents: {
            type: "carousel",
            contents: [
              {
                type: "bubble",
                body: {
                  type: "box",
                  layout: "vertical",
                  contents: [
                    {
                      type: "button",
                      action: { type: "message", label: "a".repeat(41), text: "ok" },
                    },
                  ],
                },
              },
            ],
          },
        },
      ]),
    ).toThrow(/LINE_FLEX_SCHEMA_INVALID/);
  });

  it("validateMacroTop5Overview accepts up to 25 overflow industries (30 total) and YYYY-MM date", () => {
    const mk = (rank) => ({
      rank,
      industry_id: `ind_${rank}`,
      industry_name: `產業${rank}`,
      current_state: "擴張中",
      outlook_12_36m: "需求強勁",
      demand_drivers: ["AI 伺服器"],
      supply_constraint_chokepoint: "產能吃緊",
      pricing: "漲價",
      value_chain_position: "關鍵環節",
      beneficiaries_key_suppliers: ["NVDA"],
      catalysts: { m6: "財報", y1: "擴產", y2: "新世代" },
      risks_lifecycle: "資本支出放緩",
      opportunity_score: 90 - rank,
      confidence: { data_completeness: 0.9, source_independence: 0.8, verification_status: "verified" },
      growth: {
        rate_pct: 25,
        units: "YoY",
        period: "2026 Q3",
        type: "actual",
        publisher: "SEC",
        date: "2026-12",
        source_id: "sec_edgar",
        raw_passage: "Quarterly revenue increased 25% year over year across the segment.",
      },
    });
    const doc = {
      title: "TOP5產業總覽",
      generated_at: "2026-12-25T01:00:00Z",
      horizon: "12-36M",
      industries: Array.from({ length: 5 }, (_, i) => mk(i + 1)),
      overflow_industries: Array.from({ length: 22 }, (_, i) => mk(i + 6)),
    };
    const v = validateMacroTop5Overview(doc);
    expect(v.industries).toHaveLength(5);
    expect(v.overflow_industries).toHaveLength(22);
  });

  it("options-products zero-vol bsPriceDelta and manualOptionQuoteAnswer validations", () => {
    expect(bsPriceDelta(110, 100, 30 / 365, 0, false, 0)[1]).toBe(1);
    expect(bsPriceDelta(100, 100, 30 / 365, 0, false, 0)[1]).toBe(0.5);
    expect(bsPriceDelta(90, 100, 30 / 365, 0, true, 0)[1]).toBe(1);
    const badPut = manualOptionQuoteAnswer("期權試算 ticker=NVDA type=put spot=100 strike=90 bid=88 ask=92 dte=30");
    expect(badPut).toContain("賣權權利金不得大於或等於履約價");
    const badCall = manualOptionQuoteAnswer("期權試算 ticker=NVDA type=call spot=100 strike=110 bid=98 ask=101 dte=30");
    expect(badCall).toContain("買權權利金不得大於或等於現價");
    const twOk = manualOptionQuoteAnswer("期權試算 ticker=2330.TW type=call spot=1000 strike=1100 bid=20 ask=22 dte=30");
    expect(twOk).toContain("【2330.TW】");
  });

  it("global-live handles -KY names and comma-formatted GBp prices", () => {
    expect(isCjkName("世芯-KY")).toBe(true);
    expect(normalizeSubunitPrice("1,250", "GBp")).toEqual({ price: 12.5, currency: "GBP", normalizedFrom: "GBp" });
  });
});
