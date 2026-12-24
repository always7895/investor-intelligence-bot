// @ts-nocheck
import { afterEach, expect, it, vi } from "vitest";
import { taifexEodSummary } from "../src/v213/global-live";
import { exchangeDate, expiryDayOpen } from "../src/v213/options-products";

afterEach(() => vi.useRealTimers());

/** Lunar New Year 2028 as in 2026: last trade on a Wednesday, trade again on the Monday 12 days later, the file of that day in the 01:00Z edition after it. */
it("the Taiwan option day stays on the card until the first session after the longest closure", async () => {
  const day = { schema: "v213-taifex-eod-v1", trade_date: "2028-01-19", symbols: { TAIEX: { contract: "TXO", expiries: [{ e: "202802", oi: [5, 6], c: [[30000, 1, 5, 2]], p: [[29000, 1, 6, 3]] }] } } };
  const view = { integrity: "sealed", hasSealedObject: () => true, json: async () => day };
  const at = async (time) => {
    vi.useFakeTimers();
    vi.setSystemTime(Date.parse(time));
    return (await taifexEodSummary(view, "TXO", "monthly"))?.date ?? null;
  };
  expect(await at("2028-02-01T01:30:00Z")).toBe("2028-01-19");
  expect(await at("2028-02-02T01:00:00Z")).toBe(null);
});

/** https://www.nyse.com/markets/hours-calendars, read 2026-12-24. */
const CLOSED = "2026-12-25 2027-01-01 2027-01-18 2027-02-15 2027-03-26 2027-05-31 2027-06-18 2027-07-05 2027-09-06 2027-11-25 2027-12-24 2028-01-17 2028-02-21".split(" ");
const HALF = ["2026-12-24", "2027-11-26"];
it("New York is open and closed on the days its published calendar gives, on both sides of daylight saving time", () => {
  for (let noon = Date.parse("2026-12-24T17:00:00Z"); noon < Date.parse("2028-03-01T00:00:00Z"); noon += 864e5) {
    const date = new Date(noon).toISOString().slice(0, 10), summer = date >= "2027-03-14" && date < "2027-11-07";
    const local = (hour) => Date.parse(`${date}T00:00:00Z`) + (hour + (summer ? 4 : 5)) * 36e5;
    const open = !(new Date(noon).getUTCDay() % 6 === 0 || CLOSED.includes(date));
    expect([date, exchangeDate(local(3), "US"), exchangeDate(local(23.9), "US")]).toEqual([date, date, date]);
    expect([date, ...[12.9, 13.1, 15.9, 16.1].map((h) => expiryDayOpen(local(h), "US"))]).toEqual([date, open, open && !HALF.includes(date), open && !HALF.includes(date), false]);
  }
});
