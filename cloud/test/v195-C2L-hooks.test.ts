// @ts-nocheck
// Needs the edits of C2's hook.py in shared-kit.ts and v342-sec-growth.ts.
import { describe, expect, it } from "vitest";
import { parseOptionQuote } from "../src/v213/options-products";
import { parseQuery } from "../src/v213/shared-kit";
import { v342QueryKind } from "../src/v213/v342-sec-growth";

const kind = (text) => v342QueryKind(parseQuery(text));
const option = (text) => parseOptionQuote(parseQuery(text).normalized)?.typed;

describe("a name and a code in brackets", () => {
  it("open the code, for companies and options", () => {
    for (const text of ["輝達(NVDA)", "輝達（NVDA）", "輝達 (nvda)", "NVDA(輝達)"]) {
      expect(kind(text), text).toMatchObject({ kind: "bare", ticker: "NVDA" });
      expect(option(`${text} 每週期權`)?.toUpperCase(), text).toBe("NVDA");
    }
    expect(kind("波克夏(BRK-B)")).toMatchObject({ kind: "bare", ticker: "BRK-B" });
    expect(option("雙鴻(3324.TWO) 期權")).toBe("3324.TWO");
  });
  it("leave years, plain words and other brackets alone", () => {
    expect(kind("大成鋼(2027)")).toEqual({ kind: "name", ticker: "大成鋼" });
    for (const text of ["輝達", "台積電(2330)", "Top20", "最新消息(今天)", "NVDA (US)"]) expect(parseQuery(text).normalized, text).toBe(text);
  });
});
