import { describe, expect, it } from "vitest";
import { exchangeDate, expiryDayOpen } from "../src/v213/options-products";

// Same calendar as tests/test_v195_TB.py: nyse.com/trade/hours-calendars, read 2026-12-23.
const CLOSED = new Set(
  "2026-12-25 2027-01-01 2027-01-18 2027-02-15 2027-03-26 2027-05-31 2027-06-18 2027-07-05 2027-09-06 2027-11-25 2027-12-24 2028-01-17 2028-02-21".split(" "),
);
const HALF_DAYS = new Set(["2026-12-24", "2027-11-26"]);

describe("New York close", () => {
  it("matches the exchange calendar every day from 2026-12-24 to 2028-03-31", () => {
    const wrong: string[] = [];
    for (let noon = Date.UTC(2026, 11, 24, 12); noon < Date.UTC(2028, 3, 1); noon += 86_400_000) {
      const day = new Date(noon).toISOString().slice(0, 10);
      const weekend = [0, 6].includes(new Date(noon).getUTCDay());
      const close = weekend || CLOSED.has(day) ? 0 : HALF_DAYS.has(day) ? 780 : 960;
      const midnight = [4, 5].map((h) => Date.parse(`${day}T0${h}:00:00Z`)).find((at) => exchangeDate(at, "US") === day)!;
      const closedAt = [0, 780, 960].find((minute) => !expiryDayOpen(midnight + minute * 60_000, "US"));
      const openBefore = close === 0 || expiryDayOpen(midnight + (close - 1) * 60_000, "US");
      if (closedAt !== close || !openBefore) wrong.push(`${day} ${closedAt} ${close}`);
    }
    expect(wrong).toEqual([]);
  });
});
