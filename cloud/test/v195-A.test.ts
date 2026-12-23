import { describe, expect, it } from "vitest";
import { scoreEdgeSerenity } from "../src/v213/global-live";

const screen = (extra: object): any => scoreEdgeSerenity({ symbol: "X.NS", ...extra } as any);

describe("v19.5.0 live Serenity screen", () => {
  it("does not call a company software because of its gross margin alone", () => {
    for (let gm = 0; gm < 1; gm += 0.05) {
      expect(screen({ grossMargin: gm, name: "Shadowfax Technologies" }).serenityArchetype).toBeNull();
    }
  });

  it("routes power utilities to energy, like the sealed ranking", () => {
    expect(screen({ sector: "Utilities", industry: "Utilities - Independent Power Producers" }).serenityArchetype).toBe("ENERGY_COMMODITY_CYCLICAL");
  });

  it("measures acceleration on one M&A basis for both quarters", () => {
    // Reported +30% after +26%..+34% is steady growth. The M&A haircut of the current quarter must not turn it into a slowdown step.
    const growth = (revYoyPrevQ: number) => {
      const s = screen({ revYoyQ: 0.3, revYoyPrevQ, revTtm: 1300, revTtmPrior: 1000, ttm: true, gwDelta: 200, assets: 2000, assetsYoy: 0.6, cfo: 100 });
      expect(s.flags).toContain("MA_INORGANIC_DISCOUNT");
      return s.pillars.growth;
    };
    for (let prev = 0.26; prev < 0.335; prev += 0.005) {
      expect(growth(prev + 0.005) - growth(prev)).toBeCloseTo((0.35 * 0.005) / 0.45, 6);
    }
  });
});
