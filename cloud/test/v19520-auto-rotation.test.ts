import { describe, expect, it } from "vitest";
import { flexToText } from "../src/line-messages";
import { taifexCard } from "../src/v213/global-live";
import { buildBottleneckOverviewMessages, buildBottleneckTopicMessages } from "../src/v213/v352-ux";

const toPlain = (msgs: any[]) => flexToText(msgs).map((m: any) => m.text).join("\n");

describe("v19.5.20 Full Auto-Rotation & Freshness Display", () => {
  it("buildBottleneckOverviewMessages dynamically ranks & injects live winners + shows Taipei update time", () => {
    const vm = {
      generated_at: "2026-12-27T19:20:00Z", // Taipei 12-28 03:20
      gt20: {
        asof: "2026-12-24",
        ma: "亞 12/25",
        rows: [
          [1, "SNDK", "US", 0.92, "HARDWARE_SUPPLY_BOTTLENECK", "記憶體", null, "記憶體"],
        ],
      },
      bnk: {
        asof: "2026-12-24",
        ma: "亞 12/25",
        items: {
          SNDK: ["T", 1, 96, 0.92, 0.55, "企業級高容量儲存與快閃記憶體".slice(0, 16)],
          "9999.TW": ["R", null, 91, 0.85, 0.45, "企業級高容量儲存與快閃記憶體".slice(0, 16)],
        },
      },
      rdr: { asof: "2026-12-24", rows: [] },
    };
    const ovMsgs = buildBottleneckOverviewMessages(vm, false);
    const ovTxt = JSON.stringify(ovMsgs);
    // Shows BOTH trading date + regional advance (亞 12/25) AND Taipei live update timestamp (12-28 03:20)
    expect(ovTxt).toContain("資料日 2026-12-24｜亞 12/25");
    expect(ovTxt).toContain("更新 12-28 03:20");
    // SNDK (Top20 #1) must auto-rotate ahead of 000660.KS in the memory overview preview!
    const memIdx = ovTxt.indexOf("HBM 與企業級 eSSD 記憶體");
    const slice = ovTxt.slice(memIdx, memIdx + 600);
    expect(slice.indexOf("SNDK")).toBeGreaterThan(-1);
    expect(slice.indexOf("SNDK")).toBeLessThan(slice.indexOf("000660.KS"));

    const topicTxt = toPlain(buildBottleneckTopicMessages("memory", vm, false));
    expect(topicTxt).toContain("更新 12-28 03:20");
    expect(topicTxt).toContain("9999.TW");
  });

  it("taifexCard dynamically resolves newly listed TAIFEX contracts from sealed v213:taifex-eod:v1", async () => {
    const today = new Date().toISOString().slice(0, 10);
    const futureMonth = `${new Date().getUTCFullYear() + 1}03`;
    // 2308.TW (Delta Electronics) is NOT in static 32-stock config, only in live sealed taifex-eod!
    const blob = {
      schema: "v213-taifex-eod-v1",
      trade_date: today,
      pcr: 0.5995,
      inst: { d: today, f_net: 13503, f_call: 52952, f_put: 39449 },
      symbols: {
        "2308.TW": {
          contract: "FRF",
          expiries: [{ e: futureMonth, oi: [800, 600], c: [[420, 12.5, 400, 120]], p: [[360, 8.0, 350, 90]] }],
        },
      },
    };
    const Q = {
      integrity: "sealed",
      hasSealedObject: (k: string) => k === "v213:taifex-eod:v1",
      json: async () => blob,
      text: async () => new Date().toISOString(),
    };
    const msgs = await taifexCard(Q, "2308.TW");
    expect(msgs).not.toBeNull();
    const txt = toPlain(msgs!);
    expect(txt).toContain("FRF");
    expect(txt).toContain("0.60");
    expect(txt).toContain("+13,503");
  });
});
