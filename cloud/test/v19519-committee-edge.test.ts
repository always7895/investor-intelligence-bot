import { describe, expect, it } from "vitest";
import { cleanExtras, trackRecordMessages } from "../src/v213/card-extras";
import { buildLiveGlobalCompanyMessages, edgeCommittee, edgeReverseDcf, serenityQuickScreen } from "../src/v213/global-live";
import { parseV345CompanyViewModel, sealedGlobalCard } from "../src/v213/v352-ux";
import { NOW, SCORE_WORDS, noBanned, vmCo } from "./test-harness";

describe("v19.5.19 Community Frontier: Reverse-DCF, Forensic Health, 4-Lens Committee & ICIR", () => {
  it("edgeReverseDcf matches exact Gordon Growth fixed point & strict monotonicity", () => {
    const mGordon = (1 + 0.03) / (0.10 - 0.03);
    const g0 = edgeReverseDcf(mGordon, 0.10, 0.03, 5);
    expect(g0).not.toBeNull();
    expect(Math.abs(g0! - 0.03)).toBeLessThanOrEqual(1e-4);

    let prev = -1;
    for (const m of [8, 12, 18, 25, 40, 65, 100]) {
      const g = edgeReverseDcf(m);
      expect(g).not.toBeNull();
      expect(g!).toBeGreaterThanOrEqual(prev);
      prev = g!;
    }
    for (const bad of [null, undefined, 0, -10, 0.4, 501, Number.NaN, Number.POSITIVE_INFINITY]) {
      expect(edgeReverseDcf(bad)).toBeNull();
    }
  });

  it("edgeCommittee enforces Serenity veto priority, renders cleanly with zero banned words", () => {
    const strongEq: any = {
      sym: "NVDA", name: "NVIDIA", ccy: "USD", type: "EQUITY", exch: "NASDAQ",
      px: 140, date: "2026-12-24", d1: 0.02, r6: 0.3, r1: 0.8, r2: 0.6, hi52: 150, lo52: 80, hv20: 0.34, hv60: 0.36,
      ql: { roc20: 0.12, r2: 0.82, rsv: 0.85, corr: 0.44, tag: "量價齊揚趨勢" },
      fin: {
        asOf: "2026-10-31", asOfKind: "Q", ccy: "USD", mcap: 3.0e12, mcapCcy: "USD",
        revTtm: 1.3e11, revYoy: 0.55, revYoyQ: 0.55, revYoyPrevQ: 0.48, gm: 0.74, om: 0.62,
        nm: 0.52, ni: 6.7e10, fcfm: 0.48, ownerFcfm: 0.45, fcfNi: 0.92, roic: 0.78,
        cash: 4e10, debt: 1e10, intCov: 90, sharesYoy: -0.01, revA: [6e10, 9e10, 1.3e11], opA: [3e10, 5e10, 8e10],
      },
    };
    const scr = serenityQuickScreen(strongEq);
    const cm = edgeCommittee(strongEq, scr);
    expect(cm?.fs).toEqual([9, 9]);
    expect(cm?.cv).toBe("四維共振 4/4");
    expect(cm?.rt).toBe("標準波動");
    expect(cm?.ig).not.toBeNull();

    const liveMsgs = buildLiveGlobalCompanyMessages(strongEq);
    const liveTxt = JSON.stringify(liveMsgs);
    expect(liveTxt).toContain("多維研判");
    expect(liveTxt).toContain("財報體質 9/9");
    expect(liveTxt).toContain("市場隱含成長");
    expect(liveTxt).toContain("投委會：四維共振 4/4");
    expect(liveTxt).toContain("風險分級：標準波動");
    expect(liveTxt).not.toMatch(SCORE_WORDS);
    noBanned(liveMsgs);

    // Dilution veto MUST override committee verdict & risk tier
    const vetoEq = { ...strongEq, fin: { ...strongEq.fin, sharesYoy: 0.35 } };
    const vetoScr = serenityQuickScreen(vetoEq);
    const vetoCm = edgeCommittee(vetoEq, vetoScr);
    expect(vetoCm?.cv).toBe("Serenity 否決");
    expect(vetoCm?.rt).toBe("觀察避開");

    // ETF returns null
    expect(edgeCommittee({ ...strongEq, sym: "SPY", type: "ETF" }, { veto: false })).toBeNull();
  });

  it("sealedGlobalCard & parseV345CompanyViewModel validate & render fs/ig/cv/rt with zero banned words", async () => {
    const vm: any = await vmCo();
    vm.cards.NVDA.dc = {
      ql: { z: 1.5, pct: 92, r2: 0.85, rsv: 0.78, corr: 0.42, tag: "量價齊揚趨勢", fs: [8, 9], ig: 0.145, cv: "四維共振 4/4", rt: "標準波動" },
    };
    const parsed = parseV345CompanyViewModel(vm, vm.report_sha256, NOW);
    expect(parsed?.cards.NVDA?.dc?.ql?.fs).toEqual([8, 9]);
    expect(parsed?.cards.NVDA?.dc?.ql?.ig).toBe(0.145);

    // Poisoned fs [10, 9] fails closed (drops ql)
    const vmBad: any = await vmCo();
    vmBad.cards.NVDA.dc = { ql: { fs: [10, 9], ig: 0.2 } };
    const parsedBad = parseV345CompanyViewModel(vmBad, vmBad.report_sha256, NOW);
    expect(parsedBad?.cards.NVDA?.dc?.ql).toBeUndefined();

    const card = sealedGlobalCard("NVDA", {
      nm: "輝達", mkt: "US", yoy: 0.55, px: [140, "USD", "2026-12-24"],
      ql: { pct: 92, z: 1.5, tag: "量價齊揚趨勢", r2: 0.85, fs: [8, 9], ig: 0.145, cv: "四維共振 4/4", rt: "標準波動" },
    }, null);
    const txt = JSON.stringify(card);
    expect(txt).toContain("財報體質 8/9");
    expect(txt).toContain("市場隱含成長 +14.5%/年（預期折價）");
    expect(txt).toContain("投委會：四維共振 4/4");
    expect(txt).toContain("風險分級：標準波動");
    expect(txt).not.toMatch(SCORE_WORDS);
    noBanned(card);
  });

  it("card-extras validates & renders Qlib ICIR and positive ratio and rejects poisoned icir", () => {
    const trDoc = {
      since: "2026-12-04",
      d: "2027-03-04",
      rows: [{ h: "1M", n: 20, avg: 8.5, bench: 2.1, win: 75, status: "可參考" }],
      qlib: { n: 20, ic: 0.182, ric: 0.214, icir: 1.45, icp: 0.85, ir: 1.62, mdd: -4.8, turn: 0.15 },
    };
    const holder = { tr: structuredClone(trDoc) };
    cleanExtras(holder);
    expect(holder.tr?.qlib?.icir).toBe(1.45);
    const txt = JSON.stringify(trackRecordMessages(holder.tr, true));
    expect(txt).toContain("ICIR +1.45（勝率85%）");

    const bad = { tr: { ...trDoc, qlib: { n: 20, icir: Number.POSITIVE_INFINITY } } };
    cleanExtras(bad);
    expect(bad.tr).toBeUndefined();
  });
});
