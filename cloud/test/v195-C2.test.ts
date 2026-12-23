import { describe, expect, it } from "vitest";
import * as live from "../src/v213/global-live";
import * as h from "./test-harness";

const parse = (rows: any[]): any => live.parseFundamentals({ timeseries: { result: rows } }, 10, "USD", "ZZ", null as any);

describe("v19.5.0 C2", () => {
  // A balance under 3% of yearly revenue is too small for its growth to mean anything.
  it("shows receivable and inventory growth only from 3% of revenue", () => {
    for (const [item, key] of [["AccountsReceivable", "arYoy"], ["Inventory", "invYoy"]] as const) {
      for (const balance of [0.1, 1, 2.9, 2.999, 3, 3.1, 30, 300]) {
        const got = parse([
          h.tsRow("annualTotalRevenue", [["2024-12-31", 90], ["2025-12-31", 100]]),
          h.tsRow(`annual${item}`, [["2024-12-31", balance / 3], ["2025-12-31", balance]]),
        ])[key];
        if (balance < 3) expect(got).toBeNull();
        else expect(got).toBeCloseTo(2, 6);
      }
    }
  });
});
