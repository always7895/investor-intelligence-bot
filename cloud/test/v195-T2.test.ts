// @ts-nocheck
// Old Worker bugs that had no guard (audit map bugs-a row 26): each test fails when its old bug is put back.
import { expect, it } from "vitest";
import { parseChart } from "../src/v213/global-live";
import { dataTimeText, splitLineText } from "../src/v213/shared-kit";

/** Small seeded generator (mulberry32) so a failure can be repeated. */
function seeded(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

it("shows the old-data banner only when the seal is more than 9 hours old", () => {
  const sealed = Date.parse("2026-12-18T09:00:00Z");
  for (let minutes = -60; minutes <= 30 * 60; minutes += 5) {
    const text = dataTimeText("2026-12-18T09:00:00Z", sealed + minutes * 60_000);
    expect(text.includes("舊資料"), `${minutes} min`).toBe(minutes > 9 * 60);
  }
});

it("splits text of any length into at most 5 messages of 4,900 characters and loses nothing below that limit", () => {
  const random = seeded(26);
  const letters = (text) => text.replace(/\s/g, "");
  for (let trial = 0; trial < 300; trial++) {
    const paragraphs = Array.from({ length: 1 + Math.floor(random() * 6) }, () => "字".repeat(1 + Math.floor(random() * (random() < 0.5 ? 300 : 12_000))));
    const text = paragraphs.join("\n\n");
    const messages = splitLineText(text);
    expect(messages.length).toBeLessThanOrEqual(5);
    expect(Math.max(...messages.map((m) => m.length))).toBeLessThanOrEqual(4900);
    if (messages.at(-1).includes("內容過長，已截斷")) expect(text.length).toBeGreaterThan(4900 * 2);
    else expect(letters(messages.join(""))).toBe(letters(text));
  }
});

it("warns about a one-day drop of 35% until the price is back at 85% of the close before it", () => {
  const random = seeded(27);
  const day = 86_400;
  const seen = { none: 0, active: 0, recovered: 0 };
  for (let trial = 0; trial < 400; trial++) {
    const closes = [100];
    while (closes.length < 8) closes.push(closes.at(-1) * [0.4, 0.6, 0.7, 0.95, 1, 1.05, 1.5, 2][Math.floor(random() * 8)]);
    const timestamp = closes.map((_, i) => (20_000 + i) * day);
    const chart = parseChart({ chart: { result: [{ meta: { currency: "USD" }, timestamp, indicators: { quote: [{ close: closes }] } }] } }, "X");
    const drops = closes.slice(1).map((close, i) => ({ drop: close / closes[i] - 1, after: closes.slice(i + 1), limit: closes[i] * 0.85 })).filter((d) => d.drop <= -0.35);
    const worst = (rows) => Math.min(...rows.map((d) => d.drop));
    const open = drops.filter((d) => closes.at(-1) < d.limit);
    // Never recovered: must warn. Recovered and fell again: the rule may treat it either way.
    const never = open.filter((d) => Math.max(...d.after) < d.limit);
    seen[never.length ? "active" : drops.length && !open.length ? "recovered" : "none"]++;
    if (!open.length) expect(chart.acuteBreak, closes.join(" ")).toBeNull();
    if (never.length) {
      expect(chart.acuteBreak?.drop, closes.join(" ")).toBeGreaterThanOrEqual(worst(open) - 1e-9);
      expect(chart.acuteBreak.drop).toBeLessThanOrEqual(worst(never) + 1e-9);
    }
  }
  expect(Math.min(...Object.values(seen))).toBeGreaterThan(5);
});
