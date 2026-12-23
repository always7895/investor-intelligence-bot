// @ts-nocheck
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { buildLiveGlobalCompanyMessages, liveOptionCycle } from "../src/v213/global-live";
import { bsPriceDelta, buildCoveredCallMessages, loadOptionCycle } from "../src/v213/options-products";
import { fakeFetch, stubCaches, textOf, yahooAuth } from "./test-harness";

const NOW = Date.parse("2026-12-24T15:00:00Z");
const s = (iso: string) => Date.parse(iso) / 1000;
const EXPIRY = s("2027-01-15T00:00:00Z");
const leg = (strike: number, put: boolean) => {
  const price = bsPriceDelta(100, strike, 22 / 365, 0.5, put, 0.04)[0];
  return { strike, bid: +(price * 0.98).toFixed(2), ask: +(price * 1.02).toFixed(2), openInterest: 900, volume: 90, impliedVolatility: 0.5 };
};
const chain = (earnings: object) => ({
  optionChain: { result: [{
    quote: { regularMarketPrice: 100, currency: "USD", quoteType: "EQUITY", ...earnings },
    expirationDates: [EXPIRY],
    options: [{ expirationDate: EXPIRY, calls: [105, 110, 115, 120].map((k) => leg(k, false)), puts: [80, 85, 90, 95].map((k) => leg(k, true)) }],
  }] },
});
const card = async (earnings: object) => {
  const fetcher = fakeFetch([...yahooAuth("NEWCRUMB22", "A3=c"), [/options\/NVDA/, chain(earnings)]]);
  const cycle = await liveOptionCycle({ V342_GLOBAL_LIVE_ENABLED: "true" }, "NVDA", "monthly", fetcher.fn);
  return { cycle, text: textOf(buildCoveredCallMessages(cycle, "每月期權")) };
};
const at = (iso: string, estimate: boolean) => ({ earningsTimestampStart: s(iso), earningsTimestampEnd: s(iso), isEarningsDateEstimate: estimate });

describe("REQ-07 earnings date on the cards", () => {
  beforeEach(() => { vi.useFakeTimers(); vi.setSystemTime(NOW); stubCaches(); });
  afterEach(() => { vi.useRealTimers(); vi.unstubAllGlobals(); });

  it("live option card warns, says unknown, or stays silent", async () => {
    expect((await card(at("2027-01-14T21:00:00Z", true))).text).toContain("到期前有財報（1/14 預估）");
    stubCaches();
    expect((await card({})).text).toContain("財報日未知");
    stubCaches();
    const late = (await card(at("2027-02-24T21:00:00Z", true))).text;
    expect(late).toContain("2027-01-15");
    expect(late).not.toMatch(/財報日未知|到期前有財報|財報預估/);
  });

  it("sealed option quote hands the sealed date to the card", async () => {
    const { cycle } = await card({});
    delete cycle.ed;
    const stamp = new Date(NOW).toISOString().slice(0, 19) + "Z";
    const doc = { schema: "v213-options-v2", generated_at: stamp, options: { NVDA: { monthly: { ...cycle, timestamp: stamp }, _ed: ["2027-01-12", 0] } } };
    const store = { integrity: "sealed", hasSealedObject: (k) => k === "v213:options:v2", text: async () => JSON.stringify(doc), json: async () => doc };
    const found = await loadOptionCycle(store, ["NVDA"], "monthly", NOW);
    expect(found.status).toBe("FOUND");
    expect(textOf(buildCoveredCallMessages(found.quote, "每月期權"))).toContain("到期前有財報（1/12）");
  });

  it("live company card shows the date, ETFs do not", () => {
    const eq = { sym: "MU", name: "Micron", ccy: "USD", type: "EQUITY", exch: "NMS", px: 100, date: "2026-12-23", d1: 0, r6: null, r1: null, r2: null,
      hi52: null, lo52: null, hv20: null, hv60: null, pe: null, fin: null, edge: null, ed: ["2027-03-24", 1] };
    expect(textOf(buildLiveGlobalCompanyMessages(eq))).toContain("2027-03-24（預估，可能變動）");
    expect(textOf(buildLiveGlobalCompanyMessages({ ...eq, ed: undefined }))).toContain("財報日未知");
    expect(textOf(buildLiveGlobalCompanyMessages({ ...eq, type: "ETF" }))).not.toContain("下次財報");
  });
});
