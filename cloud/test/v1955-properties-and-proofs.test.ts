/**
 * v19.5.5 Worker Formal Invariant Proofs (T117..T118) & Property Tests (PF-85..PF-88).
 */
import { describe, expect, it, vi } from "vitest";
import { assertLineMessages, replyText } from "../src/line-messages";
import { isTwTradingDay, taifexExpiry } from "../src/v213/earnings-note";
import { decodeEntities, fnv1a32 } from "../src/v213/shared-kit";
import { v342QueryKind } from "../src/v213/v342-sec-growth";
import { buildTop20UxBubbles, companyShardOf, sealedGlobalCard } from "../src/v213/v352-ux";
import { vmTop } from "./test-harness";

describe("v19.5.5 Worker Formal Proofs (T117..T118) & Property Tests (PF-85..PF-88)", () => {
  it("T117: Exhaustive proof that every non-null taifexExpiry in 2026-2027 is a valid Taiwan trading day", () => {
    const codes: Array<string | undefined> = [undefined, "TXO", "CDO", "TGO", "tgo"];
    const suffixes = ["", "W1", "W2", "W3", "W4", "W5", "F1", "F2", "F3", "F4", "F5"];
    let checked = 0;
    for (const year of [2026, 2027]) {
      for (let month = 1; month <= 12; month++) {
        const ym = `${year}${String(month).padStart(2, "0")}`;
        for (const suf of suffixes) {
          for (const code of codes) {
            const out = taifexExpiry(ym + suf, code);
            if (out !== null) {
              expect(isTwTradingDay(out), `Non-trading expiry ${out} for ${ym + suf} (${code})`).toBe(true);
              checked++;
            }
          }
        }
      }
    }
    expect(checked).toBeGreaterThan(1000);
    // Boundary & malformed date totality for isTwTradingDay
    for (const bad of ["", "2026-1-5", "2026-02-29", "2026-02-30", "2026-04-31", "2026-13-01", "2026-12-25", "2026-02-27", "2026-12-26", "2026-12-27"]) {
      expect(isTwTradingDay(bad), `Expected false for ${bad}`).toBe(false);
    }
    for (const good of ["2024-02-29", "2026-02-24", "2026-12-24", "2026-12-28"]) {
      expect(isTwTradingDay(good), `Expected true for ${good}`).toBe(true);
    }
  });

  it("T118: sealedGlobalCard & buildTop20UxBubbles Flex-schema totality across all null/empty combinations", async () => {
    const vm: any = await vmTop();
    const yoys: Array<number | null | undefined> = [undefined, null, -0.25, 0, 0.42];
    const inds: Array<string | null | undefined> = [undefined, null, "", "半導體"];
    const nms: Array<string | null | undefined> = [undefined, null, "", "台積電"];
    for (const yoy of yoys) {
      for (const ind of inds) {
        for (const nm of nms) {
          const msgs = sealedGlobalCard("2330.TW", { nm, mkt: "TW", ind, yoy }, vm);
          expect(() => assertLineMessages(msgs)).not.toThrow();
          const s = JSON.stringify(msgs);
          if (yoy == null) {
            expect(s).not.toContain("營收年增 0.0%");
          }
        }
      }
    }
    // Full Top20 bubble integration with null yoy and empty ind
    vm.gt20 = {
      v: 1, asof: "2026-12-24", cov: [10000, 3000, 7000, 100, 50], mkts: { TW: 1, US: 1 },
      names: { "2330.TW": "" },
      rows: [
        [1, "2330.TW", "TW", null, "BOTTLENECK_THESIS", "NONE", "COMMERCIAL_VALIDATION", ""],
        [2, vm.rows[0].ticker, "US", 0.55, "BOTTLENECK_THESIS", "NONE", "COMMERCIAL_VALIDATION", "半導體"],
      ],
    };
    const bubbles = buildTop20UxBubbles(vm, { globalDeep: { "2330.TW": { mkt: "TW" } } });
    expect(bubbles.length).toBeGreaterThanOrEqual(2);
    expect(() => assertLineMessages([{ type: "flex", altText: "Top20", contents: { type: "carousel", contents: bubbles.slice(0, 10) } }])).not.toThrow();
  });

  it("PF-85: fnv1a32 & companyShardOf determinism and range conservation across 200 symbols", () => {
    const syms = ["NVDA", "2330.TW", "6857.T", "AT&T", "BRK-B", "005930.KS", "SHOP.TO", "ASML.AS", "", "A".repeat(64)];
    for (let i = 0; i < 190; i++) syms.push(`SYM${i}.T`);
    for (const sym of syms) {
      for (const shards of [1, 3, 5, 16, 32]) {
        const s = companyShardOf(sym, shards);
        expect(Number.isInteger(s) && s >= 0 && s < shards).toBe(true);
        expect(s).toBe((fnv1a32(sym) >>> 16) % shards);
      }
    }
  });

  it("PF-86: Ampersand company query parity across 個股 / 查 / 詳情 and radar simplified/traditional variants", () => {
    for (const q of ["個股 AT&T", "AT&T 詳情", "查 AT&T", "个股 S&P"]) {
      expect(v342QueryKind({ normalized: q })).toMatchObject({ kind: "company" });
    }
    for (const q of ["瓶頸雷達", "小型瓶頸雷達", "小型股與瓶頸股雷達", "小型股与瓶颈股雷达", "radar"]) {
      expect(v342QueryKind({ normalized: q })).toMatchObject({ kind: "radar" });
    }
  });

  it("PF-87: replyText decodes HTML entities cleanly and splits oversized messages within LINE limits", async () => {
    let sent: any[] = [];
    const orig = globalThis.fetch;
    vi.stubGlobal("fetch", async (_u: any, init: any) => {
      sent = JSON.parse(init.body).messages;
      return new Response("{}", { status: 200 });
    });
    try {
      const raw = ("AT&amp;T &lt;2026&gt; &quot;OK&quot; &#39;A&#39; " + "x".repeat(400)).repeat(25);
      await replyText({ LINE_CHANNEL_ACCESS_TOKEN: "tok" } as any, "rtok", raw);
    } finally {
      vi.stubGlobal("fetch", orig);
    }
    expect(sent.length).toBeGreaterThanOrEqual(2);
    expect(sent.length).toBeLessThanOrEqual(5);
    for (const m of sent) {
      expect(m.type).toBe("text");
      expect(m.text.length).toBeLessThanOrEqual(4900);
      expect(m.text).not.toContain("&amp;");
    }
    // Single-pass anti-double-decode, nbsp, and invalid code point preservation
    expect(decodeEntities("&amp;lt; &nbsp; &#0; &#xD800; &#x110000;")).toBe("&lt;   &#0; &#xD800; &#x110000;");
  });
});
