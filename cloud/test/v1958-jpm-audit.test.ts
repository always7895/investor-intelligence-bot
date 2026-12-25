// @ts-nocheck
// v19.5.8 JPM MD institutional tear sheet, Neon x Carbon converged fixes & Serenity-first 12M potential ranking UI tests.
import { describe, expect, it } from "vitest";
import { assertLineMessages } from "../src/line-messages";
import { ORDER_NOTE } from "../src/v213/card-extras";
import { buildLiveGlobalCompanyMessages, liveEstimate, parseFundamentals, serenityQuickScreen } from "../src/v213/global-live";
import { utf8Bytes } from "../src/v213/shared-kit";
import { buildTop20UxBubbles, gt20Text, sealedGlobalCard } from "../src/v213/v352-ux";
import { textOf, tsRow, vmTop } from "./test-harness";

const fund = (rows, { px = 100, ccy = "USD", sym = "ZZ", mcap = 100e9 } = {}) =>
  parseFundamentals({ timeseries: { result: Object.entries(rows).map(([type, xs]) => tsRow(type, xs)) } }, px, ccy, sym, mcap, []);

describe("v19.5.8 JPM institutional tear sheet & Neon x Carbon converged fixes", () => {
  it("ORDER_NOTE accurately reflects GAAP/IFRS RPO YoY", () => {
    expect(ORDER_NOTE).toContain("財報已簽約在手訂單（RPO）年增");
    expect(ORDER_NOTE).not.toContain("12 個月內可認列");
  });

  it("handles >300% asset-light ROIC, verified zero-debt cash fortresses, leveraged negative-equity, and missing-debt EV guards", () => {
    // Asset-light monopoly with ROIC > 300% displays >300%（輕資產）, not 未列
    const highRoic = fund({
      annualTotalRevenue: [["2025-12-31", 100e9]],
      annualOperatingIncome: [["2025-12-31", 30e9]],
      annualTotalAssets: [["2025-12-31", 100e9]],
      annualTotalDebt: [["2025-12-31", 10e9]],
      annualStockholdersEquity: [["2025-12-31", 6e9]],
      annualCashAndCashEquivalents: [["2025-12-31", 10e9]],
    });
    expect(highRoic.roic).toBeNull();
    expect(highRoic.roicHigh).toBe(true);
    expect(serenityQuickScreen({ sym: "LIGHT", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: highRoic, edge: null }).lines.join("\n"))
      .toContain("ROIC >300%（輕資產）");

    // Zero-debt positive-equity cash fortress when Yahoo omits TotalDebt -> verified debtEff=0 => 現金堡壘, NEVER 負權益!
    const zeroDebtFortress = fund({
      annualTotalRevenue: [["2025-12-31", 50e9]],
      annualOperatingIncome: [["2025-12-31", 15e9]],
      annualTotalAssets: [["2025-12-31", 40e9]],
      annualStockholdersEquity: [["2025-12-31", 25e9]], // (40-25)/40 = 37.5% <= 50%
      annualCashAndCashEquivalents: [["2025-12-31", 30e9]], // ic = 0 + 25 - 30 = -5B <= 0, eq > 0
    });
    expect(zeroDebtFortress.debtEff).toBe(0);
    expect(zeroDebtFortress.negIc).toBe(true);
    expect(zeroDebtFortress.negEq).toBe(false);
    const moatFortress = serenityQuickScreen({ sym: "FORT", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: zeroDebtFortress, edge: null }).lines.find((l) => l.startsWith("巴菲特護城河："));
    expect(moatFortress).toContain("ROIC 負投入資本（現金堡壘）");
    expect(moatFortress).not.toContain("負權益");

    // Leveraged company missing TotalDebt (assets 100B, eq 10B => 90% liabilities) MUST NOT assume debt=0 for EV
    const opaqueDebt = fund({
      annualTotalRevenue: [["2025-12-31", 50e9]],
      annualOperatingIncome: [["2025-12-31", 10e9]],
      annualTotalAssets: [["2025-12-31", 100e9]],
      annualStockholdersEquity: [["2025-12-31", 10e9]],
      annualCashAndCashEquivalents: [["2025-12-31", 15e9]],
    }, { mcap: 50e9 });
    expect(opaqueDebt.debtEff).toBeNull();
    expect(serenityQuickScreen({ sym: "OPQ", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: opaqueDebt, edge: null }).lines.join("\n"))
      .not.toContain("EV／EBIT");

    // Leveraged negative-equity company (net debt, ic <= 0, opAmt > 0) -> 負權益, NEVER 現金堡壘
    const negEquityDebt = fund({
      annualTotalRevenue: [["2025-12-31", 5e9]],
      annualOperatingIncome: [["2025-12-31", 1e9]],
      annualTotalAssets: [["2025-12-31", 3e9]],
      annualTotalDebt: [["2025-12-31", 1.8e9]],
      annualStockholdersEquity: [["2025-12-31", -1.9e9]],
      annualCashAndCashEquivalents: [["2025-12-31", 0.9e9]],
    });
    expect(negEquityDebt.negIc).toBe(true);
    expect(negEquityDebt.negEq).toBe(true);
    const moatDebt = serenityQuickScreen({ sym: "VRSN", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: negEquityDebt, edge: null }).lines.find((l) => l.startsWith("巴菲特護城河："));
    expect(moatDebt).toContain("ROIC 負投入資本（負權益）");
    expect(moatDebt).toContain("淨負債 USD 900M（0.9 倍 EBIT）");
    expect(moatDebt).not.toContain("現金堡壘");

    // Extreme EV/EBIT >= 500 with no other moat metrics must NOT render an empty 巴菲特護城河 line
    const hugeEv = fund({
      annualTotalRevenue: [["2025-12-31", 10e6]],
      annualOperatingIncome: [["2025-12-31", 1e6]],
      annualTotalDebt: [["2025-12-31", 0]],
    }, { mcap: 100e9 });
    expect(serenityQuickScreen({ sym: "HUGE", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: hugeEv, edge: null }).lines.some((l) => l.startsWith("巴菲特護城河："))).toBe(false);
  });

  it("requires reported SBC for ownerFcfm/Rule of 40, guards stale annual EBIT, and disambiguates FCF 殖利率", () => {
    // Missing SBC -> ownerFcfm is null (no fake True Rule of 40)
    const noSbc = fund({
      annualTotalRevenue: [["2024-12-31", 10e9], ["2025-12-31", 15e9]],
      annualGrossProfit: [["2025-12-31", 12e9]],
      annualOperatingIncome: [["2025-12-31", 4e9]],
      annualFreeCashFlow: [["2025-12-31", 4.5e9]],
      annualTotalDebt: [["2025-12-31", 0]],
      annualCashAndCashEquivalents: [["2025-12-31", 2e9]],
    });
    expect(noSbc.ownerFcfm).toBeNull();
    const moatNoSbc = serenityQuickScreen({ sym: "NOSBC", sector: "Technology", industry: "Software - Infrastructure", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: noSbc, edge: null }).lines.find((l) => l.startsWith("巴菲特護城河："));
    expect(moatNoSbc).toContain("實質 FCF 率 未列");
    expect(moatNoSbc).not.toContain("真實40法則");

    // Stale annual EBIT (>400 days older than latest quarter) is dropped
    const staleOp = fund({
      quarterlyTotalRevenue: [["2026-09-30", 5e9]],
      annualOperatingIncome: [["2024-12-31", 2e9]],
    });
    expect(staleOp.opAmt).toBeNull();

    // Full institutional tear sheet with EV/EBIT, Net Debt/EBIT, FCF 殖利率, and True Rule of 40
    const swFin = fund({
      annualTotalRevenue: [["2024-12-31", 10e9], ["2025-12-31", 15e9]],
      annualGrossProfit: [["2025-12-31", 12e9]],
      annualOperatingIncome: [["2024-12-31", 2e9], ["2025-12-31", 4e9]],
      annualFreeCashFlow: [["2025-12-31", 4.5e9]],
      annualStockBasedCompensation: [["2025-12-31", 1.5e9]],
      annualTotalAssets: [["2025-12-31", 30e9]],
      annualTotalDebt: [["2025-12-31", 14e9]],
      annualStockholdersEquity: [["2025-12-31", 10e9]],
      annualCashAndCashEquivalents: [["2025-12-31", 6e9]],
    }, { sym: "SAAS", mcap: 100e9 });
    const moatSw = serenityQuickScreen({ sym: "SAAS", sector: "Technology", industry: "Software - Infrastructure", ccy: "USD", px: 100, lo52: 80, hi52: 120, fin: swFin, edge: null }).lines.find((l) => l.startsWith("巴菲特護城河："));
    expect(moatSw).toContain("FCF 殖利率 +3.0%");
    expect(moatSw).toContain("淨負債 USD 8B（2.0 倍 EBIT）");
    expect(moatSw).toContain("EV／EBIT 27.0 倍");
    expect(moatSw).toContain("EV／毛利 9.0 倍");
    expect(moatSw).toContain("真實40法則 70%");
    expect(moatSw).not.toMatch(/\d+x/i);

    // Quarterly consensus rejects wild q1 outlier (symmetric with Python _l2)
    const badQ1Est = liveEstimate({
      sym: "Q1BAD", ccy: "USD", px: 100, date: "2026-12-25",
      fin: { asOf: "2026-09-30", ccy: "USD", revTtm: 40e9, revYoy: 0.2 },
      consensus: { ccy: "USD", y: [], q: [{ p: "0q", v: 12e9, n: 5 }, { p: "+1q", v: 500e9, n: 5 }] },
    });
    expect(badQ1Est.note).not.toContain("分析師季度共識");
  });

  it("Global Top20 cover/text reflect p12 ranking only when p12 exists, Top 5 fallback renders #rank chip, and live card stays <= 28KB", async () => {
    const vm = await vmTop();
    vm.gt20 = {
      v: 1, asof: "2026-12-25", cov: [12000, 5000, 7000, 120, 45], mkts: { US: 2 },
      rows: [
        [1, "IESC", "US", 0.55, "BOTTLENECK_THESIS", "NONE", null, "電力工程"],
        [2, "MU", "US", 3.66, "BOTTLENECK_THESIS", "NONE", null, "記憶體"],
      ],
    };
    // Without x.p12 (degraded), truthfully says Serenity 嚴格標準
    expect(textOf(buildTop20UxBubbles(vm, {})[0])).toContain("Serenity 嚴格標準");
    expect(gt20Text(vm)[0].text).not.toContain("12M 股價成長潛力排序");

    // With x.p12, advertises Serenity 優先｜12M 潛力排序
    vm.x = { IESC: { p12: 82.4, o12: 106.5, oB: "R" }, MU: { p12: 54.4, o12: 54.4, oB: "V" } };
    const cover = textOf(buildTop20UxBubbles(vm, {})[0]);
    expect(cover).toContain("Serenity 優先｜12M 潛力排序");
    expect(cover).not.toMatch(/分數|評分|(?<!非)目標價/);
    const txt = gt20Text(vm)[0].text;
    expect(txt).toContain("Serenity 優先・依 12M 股價成長潛力排序");
    expect(txt).toContain("財報已簽約在手訂單（RPO）年增");

    // Top 5 sealedGlobalCard carries #1 chip & 完整報告 CTA
    const top5Card = sealedGlobalCard("IESC", { gr: 1, mkt: "US", nm: "IES Holdings", yoy: 0.55, ind: "電力工程" }, vm);
    assertLineMessages(top5Card);
    const cardTxt = textOf(top5Card);
    expect(cardTxt).toContain('"#1"');
    expect(cardTxt).toContain("全球 Top20");
    expect(cardTxt).toContain("完整報告");

    // Live company card 28KB single-bubble guard
    const hugeMsg = buildLiveGlobalCompanyMessages({
      sym: "BIG", name: "Big Co", ccy: "USD", type: "EQUITY", exch: "NASDAQ", px: 100, date: "2026-12-25",
      d1: 0.01, r6: 0.1, r1: 0.2, r2: 0.15, hi52: 120, lo52: 80, hv20: 0.3, hv60: 0.35,
      fin: null, edge: null, zh: null, pe: 20,
    }, { note: "x".repeat(25000) });
    expect(utf8Bytes(hugeMsg[0].contents.contents[0])).toBeLessThanOrEqual(28_000);
  });
});
