import { describe, expect, it } from "vitest";
import { exchangeDate, expiryDayOpen } from "../src/v213/options-products";
import { parseLookup, resolveLookup } from "../src/v213/v348-lookup";
import { aliasSymbol, knownCode } from "../src/v213/global-live";

// The offsets are hand-written; the platform time-zone database is the reference (scripts side: tests/test_v195_E.py).
describe("daylight saving", () => {
  it.each([
    ["US", "America/New_York"],
    ["STOCKHOLM", "Europe/Stockholm"],
    ["TAIFEX", "Asia/Taipei"],
  ])("%s exchange date and close match the time zone database, 2026 to 2029", (venue, timeZone) => {
    const format = new Intl.DateTimeFormat("sv-SE", { timeZone, dateStyle: "short", timeStyle: "short" });
    const wrong: string[] = [];
    for (let at = Date.UTC(2026, 0, 1); at < Date.UTC(2030, 0, 1); at += 3600_000) {
      const [day, time] = format.format(at).split(" ");
      if (exchangeDate(at, venue) !== day) wrong.push(new Date(at).toISOString());
      const minutes = Number(time!.slice(0, 2)) * 60 + Number(time!.slice(3));
      const close = venue === "TAIFEX" ? 810 : 1050;
      if (venue !== "US" && expiryDayOpen(at, venue) !== minutes < close) wrong.push(`close ${new Date(at).toISOString()}`);
    }
    expect(wrong).toEqual([]);
  }, 60_000);
});

describe("bare numeric codes", () => {
  const row = (s: string, a: string[]) => ({ s, a, n: s, x: "X", c: "JPY", k: "JAPAN", i: null, cv: 0, src: "POOL" });
  const rows = parseLookup({ v: 1, rows: [row("4502.T", []), row("9984.T", ["9984"]), row("2330.TW", ["2330"]), row("6223.TWO", []), row("000660.KS", [])] });

  it("does not open a Japanese or Hong Kong listing just because it is the only sealed one", () => {
    expect(resolveLookup(rows, "4502")).toBeNull();
    expect(resolveLookup(rows, "4502.T")?.s).toBe("4502.T");
    expect(resolveLookup(rows, "9984")?.s).toBe("9984.T");
    expect(["2330", "6223", "000660"].map((code) => resolveLookup(rows, code)?.s)).toEqual(["2330.TW", "6223.TWO", "000660.KS"]);
  });

  it("keeps no built-in shortcut from a Taiwan code to a foreign company", () => {
    for (const code of ["2423", "6758", "4502", "8411", "6920", "7974"]) expect([code, aliasSymbol(code), knownCode(code)]).toEqual([code, null, false]);
    expect(aliasSymbol("9988")).toBe("9988.HK");
    expect(aliasSymbol("索尼")).toBe("6758.T");
  });
});
