import { describe, expect, it } from "vitest";
import {
  assertLineMessages,
  bubble,
  flexCarousel,
  hdrBox,
  paperBox,
  uiText,
} from "../src/line-messages";
import * as ce from "../src/v213/card-extras";
import * as mp from "../src/v213/macro-products";
import * as oi from "../src/v213/option-ideas";
import * as sk from "../src/v213/shared-kit";

const normCdf: (x: number) => number = (sk as any).normCdf ?? oi.normCdf;
const bsPriceDelta: (s: number, k: number, t: number, iv: number, put: boolean, r?: number) => [number, number] | null =
  (sk as any).bsPriceDelta ?? oi.bsPriceDelta;
const impliedVol: (p: number, s: number, k: number, t: number, put: boolean, r?: number) => number | null =
  (sk as any).impliedVol ?? oi.impliedVol;
const bsGreeks: ((s: number, k: number, t: number, iv: number, put?: boolean, r?: number) => any) | undefined =
  (sk as any).bsGreeks ?? (oi as any).bsGreeks;

function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

describe("v19.5.24 Wall Street Quant, Black-Scholes PDE/Greeks & Flex Bounds", () => {
  it("T14: proves Black-Scholes put-call parity, delta parity, IV round-trip & PDE/Greeks invariants across 100 trials", () => {
    const rand = mulberry32(1952414);

    // Fail-closed degenerate guards
    expect(bsPriceDelta(0, 100, 0.25, 0.3, false, 0.04)).toBeNull();
    expect(bsPriceDelta(100, -10, 0.25, 0.3, false, 0.04)).toBeNull();
    expect(bsPriceDelta(100, 100, 0, 0.3, false, 0.04)).toBeNull();
    expect(bsPriceDelta(100, 100, 0.25, -0.05, false, 0.04)).toBeNull();

    // Normal CDF symmetry Phi(x) + Phi(-x) == 1
    for (let i = 0; i < 60; i++) {
      const z = (rand() - 0.5) * 14;
      expect(normCdf(z) + normCdf(-z)).toBeCloseTo(1, 10);
    }

    for (let i = 0; i < 100; i++) {
      const spot = 20 + rand() * 780;
      const strike = spot * (0.8 + rand() * 0.4);
      const t = 14 / 365 + rand() * 1.25;
      const iv = 0.15 + rand() * 0.75;
      const r = 0.04;

      const call = bsPriceDelta(spot, strike, t, iv, false, r);
      const put = bsPriceDelta(spot, strike, t, iv, true, r);
      expect(call).not.toBeNull();
      expect(put).not.toBeNull();

      const [cPrice, cDelta] = call!;
      const [pPrice, pDeltaRaw] = put!;

      // Put-Call Parity: C - P = S - K * exp(-r * T)
      expect(cPrice - pPrice).toBeCloseTo(spot - strike * Math.exp(-r * t), 6);

      // Delta Parity: signed Delta_C - Delta_P == 1 (bsPriceDelta stores unsigned |Delta_P| = N(-d1))
      const signedPutDelta = pDeltaRaw >= 0 ? -pDeltaRaw : pDeltaRaw;
      expect(cDelta - signedPutDelta).toBeCloseTo(1, 6);

      // Implied Volatility exact round-trip inversion
      if (cPrice > 0.05) {
        const ivBackC = impliedVol(cPrice, spot, strike, t, false, r);
        expect(ivBackC).not.toBeNull();
        expect(ivBackC!).toBeCloseTo(iv, 5);
      }
      if (pPrice > 0.05) {
        const ivBackP = impliedVol(pPrice, spot, strike, t, true, r);
        expect(ivBackP).not.toBeNull();
        expect(ivBackP!).toBeCloseTo(iv, 5);
      }

      if (typeof bsGreeks === "function") {
        const gc = bsGreeks(spot, strike, t, iv, false, r);
        const gp = bsGreeks(spot, strike, t, iv, true, r);
        expect(gc).not.toBeNull();
        expect(gp).not.toBeNull();
        const gammaC = gc.gamma;
        const vegaC = gc.vega;
        const thetaAnn = (gc.thetaAnn ?? (gc.thetaDay ?? gc.theta_day) * 365);
        expect(gammaC).toBeGreaterThan(0);
        expect(vegaC).toBeGreaterThan(0);
        expect(gammaC).toBeCloseTo(gp.gamma, 7);
        expect(vegaC).toBeCloseTo(gp.vega, 6);
        if (Number.isFinite(thetaAnn)) {
          const pdeResidual = thetaAnn + 0.5 * iv * iv * spot * spot * gammaC + r * spot * cDelta - r * cPrice;
          expect(Math.abs(pdeResidual)).toBeLessThan(1e-4 * spot);
        }
      }
    }
  });

  it("T17/T18: enforces cleanExtras schema safety, MTM track-record compatibility & <= 28,000 B LINE Flex bounds", () => {
    const trPayload: any = {
      since: "2026-12-04",
      d: "2027-01-01",
      rows: [
        { h: "1M", n: 18, status: "已滿期", avg: 8.4, bench: 2.1, spy: 1.9, win: 72.2 },
        { h: "3M", n: 0, status: "累積中", avg: null, bench: null, spy: null, win: null },
        { h: "6M", n: 0, status: "累積中", avg: null, bench: null, spy: null, win: null },
        { h: "12M", n: 0, status: "累積中", avg: null, bench: null, spy: null, win: null },
      ],
      p12: { n: 0, status: "累積中", mae: null, bias: null },
      qlib: { n: 24, ir: 1.85, mdd: -4.2, ic: 0.14, ric: 0.16, icir: 1.42, icp: 68.0, turn: 12.5 },
      mtm: {
        days: 28,
        net: 0.114,
        spy: 0.026,
        uni: 0.019,
        alpha: 0.088,
        cvar95: -0.0235,
        cdar95: -0.041,
        sortino: 2.45,
        ulcer: 0.0172,
        dsr: 0.93,
      },
    };

    const body: any = {
      x: {
        NVDA: {
          p12: 34.5,
          r12: 48.0,
          rB: 1,
          pe: 32.4,
          peP: "2026-12",
          dy: 0.04,
          dyP: "2026-12",
          pr: "AI GPU 與 NVLink 機櫃互連系統",
          cu: "全球四大雲端服務商",
          ed: "2027-02-24",
          es: 1,
          badControlField: "\u0007DROP_ME",
        },
      },
      tr: trPayload,
      hs: [
        ["SEC 財報", "ok", "2027-01-02T01:00Z"],
        ["海外公告", "ok", "2027-01-02T01:00Z", ""],
      ],
    };

    ce.cleanExtras(body);
    expect(body.x?.NVDA?.p12).toBe(34.5);
    expect(body.x?.NVDA?.badControlField).toBeUndefined();
    expect(body.tr).toBeDefined();

    for (const asText of [false, true]) {
      const msgs = ce.trackRecordMessages(body.tr, asText);
      expect(() => assertLineMessages(msgs)).not.toThrow();
      for (const m of msgs) {
        if (m.type === "flex") {
          for (const b of m.contents.contents) {
            expect(sk.utf8Bytes(b)).toBeLessThanOrEqual(28_000);
          }
          expect(sk.utf8Bytes(m.contents)).toBeLessThanOrEqual(48_000);
        }
      }
    }

    // Oversized > 28,000 B bubble must be rejected fail-closed by assertLineMessages
    const hugeBubble = bubble(
      hdrBox([uiText("Oversized Test", "md", "#FFFFFF")]),
      paperBox([uiText("甲".repeat(10_000), "xs", "#111418")]),
    );
    expect(sk.utf8Bytes(hugeBubble)).toBeGreaterThan(28_000);
    expect(() => flexCarousel("超限測試", [hugeBubble])).toThrow(/LINE_FLEX_BUBBLE_INVALID|LINE_FLEX_CAROUSEL_TOO_LARGE/);

    // Macro FRED formatter handles base + v19.5.24 expanded credit/liquidity regime fields cleanly
    const fredLine = mp.formatFredLine({
      vix_ratio: 0.91,
      dfii10: 1.85,
      net_liquidity_b: 6120,
      hy_oas: 2.88,
      ig_oas: 0.84,
      nfci: -0.52,
      t10y3m: 0.35,
      usd_broad: 125.4,
      regime: "EXPANSION",
    });
    expect(typeof fredLine).toBe("string");
    expect((fredLine ?? "").length).toBeGreaterThan(4);
  });
});
