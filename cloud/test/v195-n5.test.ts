import { describe, expect, it } from "vitest";
import { calendarEarnings, earningsBeforeExpiry, nextEarnings, nextEarningsText, taifexExpiry } from "../src/v213/earnings-note";

const NOW = Date.parse("2026-12-24T02:00:00Z");
const s = (iso: string) => Date.parse(iso) / 1000;
const EST = -18_000_000;

describe("next earnings date from a Yahoo quote row", () => {
  it("takes Start, not the last report in earningsTimestamp (MU, 2026-12-23)", () => {
    const quote = {
      earningsTimestamp: 1797541200, earningsTimestampStart: 1805918400, earningsTimestampEnd: 1805918400,
      isEarningsDateEstimate: true, gmtOffSetMilliseconds: EST,
    };
    expect(nextEarnings(quote, NOW)).toEqual(["2027-03-24", 1]);
  });
  it("keeps a confirmed date and uses the exchange's own day", () => {
    const at = s("2027-01-29T01:00:00Z"); // 20:00 on 28 January in New York
    const quote = { earningsTimestamp: at, earningsTimestampStart: at, earningsTimestampEnd: at,
      isEarningsDateEstimate: false, gmtOffSetMilliseconds: EST };
    expect(nextEarnings(quote, NOW)).toEqual(["2027-01-28", 0]);
  });
  it("gives null for a stale window, no fields and a date beyond one year", () => {
    const old = { earningsTimestampStart: s("2025-08-06T10:59:00Z"), earningsTimestampEnd: s("2025-08-11T12:00:00Z") };
    for (const quote of [old, {}, null, { earningsTimestampStart: s("2029-01-01T00:00:00Z") }, { earningsTimestampStart: 9e15 }])
      expect(nextEarnings(quote, NOW)).toBeNull();
  });
  it("reads calendarEvents of quoteSummary (rows of 2026-12-24)", () => {
    const events = (raw: number[], estimate: boolean) => ({ earnings: { earningsDate: raw.map((r) => ({ raw: r })), isEarningsDateEstimate: estimate } });
    expect(calendarEarnings(events([1799933400], false), NOW)).toEqual(["2027-01-14", 0]); // JPM
    expect(calendarEarnings(events([1799920800], true), NOW)).toEqual(["2027-01-14", 1]); // 2330.TW
    expect(calendarEarnings(events([], true), NOW)).toBeNull(); // 3680.TWO
    expect(calendarEarnings(undefined, NOW)).toBeNull();
    expect(calendarEarnings(null, NOW)).toBe(false); // SPY
  });
  it("marks a range and a missing flag as estimated", () => {
    const start = s("2027-02-01T21:00:00Z");
    expect(nextEarnings({ earningsTimestampStart: start, earningsTimestampEnd: start + 4 * 86400, isEarningsDateEstimate: false }, NOW))
      .toEqual(["2027-02-01", 1]);
    expect(nextEarnings({ earningsTimestampStart: start, earningsTimestampEnd: start }, NOW)).toEqual(["2027-02-01", 1]);
  });
});

describe("card text", () => {
  it("warns on and before the expiry, and says unknown", () => {
    expect(earningsBeforeExpiry(["2026-12-28", 1], "2026-12-28", NOW)).toBe("到期前有財報（12/28 預估）");
    expect(earningsBeforeExpiry(["2027-01-14", 0], "2027-01-15", NOW)).toBe("到期前有財報（1/14）");
    for (const none of [null, undefined, ["2026-12-23", 0], ["2026-13-40", 1], "2027-01-14"])
      expect(earningsBeforeExpiry(none, "2027-01-15", NOW)).toBe("財報日未知");
  });
  it("says that an estimate just after the expiry can move forward", () => {
    expect(earningsBeforeExpiry(["2027-01-21", 1], "2027-01-15", NOW)).toBe("財報預估 1/21，離到期很近，可能提前到到期前");
    expect(earningsBeforeExpiry(["2027-01-21", 0], "2027-01-15", NOW)).toBeNull();
    expect(earningsBeforeExpiry(["2027-01-23", 1], "2027-01-15", NOW)).toBeNull();
  });
  it("has no line for a fund and knows the TAIFEX expiries", () => {
    expect(earningsBeforeExpiry(nextEarnings({ quoteType: "ETF" }, NOW), "2027-01-15", NOW)).toBeNull();
    expect(["202701", "202701W1", "202701F2", "202613", "x"].map(taifexExpiry))
      .toEqual(["2027-01-20", "2027-01-06", "2027-01-08", null, null]);
  });
  it("company card line", () => {
    expect(nextEarningsText(["2027-03-24", 1], NOW)).toBe("2027-03-24（預估，可能變動）");
    expect(nextEarningsText(["2027-01-28", 0], NOW)).toBe("2027-01-28");
    expect(nextEarningsText(null, NOW)).toBe("財報日未知");
  });
  it("every date up to the expiry gives a warning, whatever the flag", () => {
    for (let i = 0; i < 400; i++) {
      const date = new Date(NOW + ((i * 37) % 400) * 864e5).toISOString().slice(0, 10);
      const expiry = new Date(NOW + ((i * 53) % 400) * 864e5).toISOString().slice(0, 10);
      const line = earningsBeforeExpiry([date, i % 2], expiry, NOW);
      expect(Boolean(line?.startsWith("到期前有財報"))).toBe(date <= expiry);
    }
  });
});
