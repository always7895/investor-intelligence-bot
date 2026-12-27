import { describe, expect, it } from "vitest";
import { edgeAlpha158 } from "../src/v213/global-live";
import { cleanExtras, trackRecordMessages } from "../src/v213/card-extras";
import { buildCoveredCallMessages } from "../src/v213/options-products";
import { parseV345CompanyViewModel, sealedGlobalCard } from "../src/v213/v352-ux";
import { NOW, optionsDoc, vmCo } from "./test-harness";

describe("v19.5.17 Qlib Edge Alpha158, Track Record Risk/IC & Sell Call Guard", () => {
  it("edgeAlpha158 enforces mathematical bounds across randomized and degenerate price series", () => {
    let seed = 19517;
    const rand = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 0x100000000);
    for (let t = 0; t < 50; t++) {
      const n = 21 + Math.floor(rand() * 50);
      let p = 10 + rand() * 400;
      const cs: number[] = [];
      const vs: number[] = [];
      for (let i = 0; i < n; i++) {
        p = Math.max(0.05, p * (1 + (rand() - 0.5) * 0.14));
        cs.push(p);
        vs.push(Math.floor(rand() * 1e7));
      }
      const ql = edgeAlpha158(cs, vs);
      expect(ql).not.toBeNull();
      expect(ql!.r2).toBeGreaterThanOrEqual(0);
      expect(ql!.r2).toBeLessThanOrEqual(1);
      expect(ql!.rsv).toBeGreaterThanOrEqual(0);
      expect(ql!.rsv).toBeLessThanOrEqual(1);
      if (ql!.corr !== undefined) {
        expect(ql!.corr).toBeGreaterThanOrEqual(-1);
        expect(ql!.corr).toBeLessThanOrEqual(1);
      }
    }

    // Linear institutional uptrend with rising volume -> 量價齊揚趨勢
    const upC = Array.from({ length: 30 }, (_, i) => 100 + i * 2);
    const upV = Array.from({ length: 30 }, (_, i) => 100000 + i * 5000);
    const up = edgeAlpha158(upC, upV);
    expect(up?.r2).toBeGreaterThanOrEqual(0.99);
    expect(up?.tag).toBe("量價齊揚趨勢");

    // Constant prices & poisoned lengths fail cleanly without NaN
    const flat = edgeAlpha158(Array(25).fill(50), Array(25).fill(1000));
    expect(flat?.r2).toBe(0);
    expect(flat?.rsv).toBe(0.5);
    expect(edgeAlpha158([100, 101])).toBeNull();
    // Misaligned / NaN closes must not misalign volumes
    const dirty = edgeAlpha158([...upC.slice(0, 10), Number.NaN, ...upC.slice(10)], Array(31).fill(1000));
    expect(dirty).not.toBeNull();
    expect(dirty?.corr).toBeUndefined();
  });

  it("cleanExtras & trackRecordMessages validate and render Qlib IC/IR/MaxDD/Turnover", () => {
    const trDoc: any = {
      since: "2026-12-04",
      d: "2026-12-27",
      rows: [
        { h: "1M", n: 5, avg: 4.2, bench: 1.5, win: 80.0, status: "觀察中", spy: 1.8 },
      ],
      p12: { n: 0, mae: null, bias: null, status: "觀察中" },
      qlib: { n: 5, ic: 0.142, ric: 0.185, ir: 1.62, mdd: -4.8, turn: 0.15 },
    };
    const body = { tr: structuredClone(trDoc) };
    cleanExtras(body);
    expect(body.tr?.qlib?.ir).toBe(1.62);

    const msgs = trackRecordMessages(body.tr, true);
    const text = msgs[0].text as string;
    expect(text).toContain("Qlib 風險評估");
    expect(text).toContain("IC +0.142");
    expect(text).toContain("RankIC +0.185");
    expect(text).toContain("資訊比 IR 1.62");
    expect(text).toContain("最大回撤 -4.8%");
    expect(text).toContain("平均換手 15%");

    // Poisoned qlib field fails closed
    const bad = { tr: { ...trDoc, qlib: { n: 5, ir: Number.POSITIVE_INFINITY } } };
    cleanExtras(bad);
    expect(bad.tr).toBeUndefined();
  });

  it("cleanDeep allows valid ql & sealedGlobalCard renders Qlib cross-sectional + Alpha158 line", async () => {
    const vm: any = await vmCo();
    vm.cards.NVDA.dc = {
      bf: { roic: 0.3775, iroic: 0.412, owner_fcf_margin: 0.159, net_cash_usd: 2.9e9, ev_to_gp: 11.18, interest_coverage: 42.5 },
      ql: { z: 1.42, pct: 88.5, r2: 0.84, rsv: 0.78, corr: 0.45, roc20: 0.12, tag: "量價齊揚趨勢" },
    };
    const parsed = parseV345CompanyViewModel(vm, vm.report_sha256, NOW);
    expect(parsed?.cards.NVDA?.dc?.ql?.pct).toBe(88.5);
    expect(parsed?.cards.NVDA?.dc?.bf?.iroic).toBe(0.412);

    const card = sealedGlobalCard("AMAT", {
      nm: "Applied Materials",
      mkt: "US",
      px: [297.5, "USD", "2026-12-24"],
      bf: { roic: 0.3775, iroic: 0.412 },
      ql: { z: 1.42, pct: 88.5, r2: 0.84, rsv: 0.78, corr: 0.45, tag: "量價齊揚趨勢" },
    }, null);
    const bodyText = JSON.stringify(card);
    expect(bodyText).toContain("Qlib 量化");
    expect(bodyText).toContain("橫截面 PR 89");
    expect(bodyText).toContain("量價齊揚趨勢");
    expect(bodyText).toContain("趨勢線性 R² 84%");
  });

  it("buildCoveredCallMessages emits Qlib high-linearity uptrend sell-away warning", () => {
    const cycle: any = optionsDoc().options.NVDA.monthly;
    const msgs = buildCoveredCallMessages(cycle, "每月期權", {
      ql: { r2: 0.86, roc20: 0.14, rsv: 0.88, corr: 0.52, tag: "量價齊揚趨勢" },
    });
    expect(JSON.stringify(msgs)).toContain("Qlib 趨勢線性度高（R² 86%）");

    const divMsgs = buildCoveredCallMessages(cycle, "每月期權", {
      ql: { r2: 0.35, roc20: 0.05, rsv: 0.94, corr: -0.35, tag: "量價背離警示" },
    });
    expect(JSON.stringify(divMsgs)).toContain("Qlib 高檔量價背離（RSV 94%）");
  });
});
