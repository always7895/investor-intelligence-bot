// @ts-nocheck
import { describe, expect, it, vi } from "vitest";
import { V213BroadcastDedupe } from "../src/v213/v342-line";
import worker from "../src/v213/v342-production-worker";
import * as h from "./test-harness";

const HOUR = 36e5;
const T3_TIMEOUT = 60_000 * (process.env.T3_CASES ? 60 : 1); // T3_CASES=5000 runs a longer search

/** LINE's published limits, written down here so that a mistake in the Worker's own check cannot hide. */
function lineErrors(messages) {
  const errors = [];
  const check = (ok, what) => ok || errors.push(what);
  const action = (a, where, labelMax) => {
    if (a.type === "message") check(a.text && a.text.length <= 300, `${where} action text`);
    else if (a.type === "uri") check(/^(https?|line|tel):/.test(a.uri) && a.uri.length <= 1000, `${where} uri`);
    else check(false, `${where} action type ${a.type}`);
    if (labelMax) check(a.label && a.label.length <= labelMax, `${where} label ${a.label}`);
  };
  const walk = (node) => {
    if (Array.isArray(node)) return node.forEach(walk);
    if (!node || typeof node !== "object") return;
    if (node.type === "text") check(node.contents?.length || node.text, "empty text");
    if (node.type === "button") action(node.action, "button", 40);
    else if (node.action) action(node.action, node.type, 0);
    for (const part of ["header", "hero", "body", "footer", "contents"]) walk(node[part]);
  };
  check(messages.length >= 1 && messages.length <= 5, `${messages.length} messages`);
  for (const m of messages) {
    if (m.type === "text") check(m.text.trim() && m.text.length <= 5000, `text ${m.text.length}`);
    else {
      const bubbles = m.contents.type === "carousel" ? m.contents.contents : [m.contents];
      check(m.altText && m.altText.length <= 400, "altText");
      check(bubbles.length >= 1 && bubbles.length <= 12, `${bubbles.length} bubbles`);
      check(h.bytes(m.contents) <= 50_000, `carousel ${h.bytes(m.contents)} B`);
      bubbles.forEach((b) => check(h.bytes(b) <= 30_000, `bubble ${h.bytes(b)} B`));
      walk(m.contents);
    }
    const items = m.quickReply?.items ?? [];
    check(items.length <= 13, `${items.length} quick replies`);
    items.forEach((i) => action(i.action, "quick reply", 20));
  }
  check(JSON.stringify(messages).isWellFormed(), "broken surrogate pair");
  return errors;
}

/** Sends the text through the real webhook, each time as another friend, and checks what LINE would receive. */
async function checkReply(world, user, text) {
  const { status, messages } = await world.post(worker, `U${user.toString(16).padStart(32, "0")}`, text);
  expect(status, text.slice(0, 60)).toBe(200);
  expect(messages && lineErrors(messages), text.slice(0, 60)).toEqual([]);
  return messages.some((m) => m.type === "flex");
}

describe("implicit invariants", () => {
  it("one key has at most one claim that was not released unsent: every sequence of five actions, with lapses of 11 minutes and 80 hours", async () => {
    const actions = ["claim:a", "claim:b", "complete:a", "complete:b", "uncertain:a", "uncertain:b", "release:a", 11 / 60, 80];
    // Breadth first over the distinct states instead of 9^5 runs; the state is the stored record plus the clock.
    let states = new Map([["", { record: undefined, now: h.NOW, claims: 0 }]]);
    for (let depth = 0; depth < 5; depth++) {
      const next = new Map();
      for (const { record, now, claims } of states.values())
        for (const action of actions) {
          let after = { record, now, claims };
          if (typeof action === "number") after.now = now + action * HOUR;
          else {
            vi.setSystemTime(now);
            const storage = { get: async () => structuredClone(after.record), put: async (_key, value) => { after.record = structuredClone(value); }, delete: async () => { after.record = undefined; } };
            const [name, token] = action.split(":");
            const reply = await new V213BroadcastDedupe({ storage }).fetch(new Request("https://dedupe.internal/action", { method: "POST", body: JSON.stringify({ action: name, token }) }));
            const result = await reply.json();
            if (result.claimed === true) after.claims++;
            if (result.released === true) after.claims--; // refused before sending: the next check may claim again
          }
          expect(after.claims).toBeLessThanOrEqual(1);
          next.set(JSON.stringify(after), after);
        }
      states = next;
    }
    expect([...states.values()].some((s) => s.claims === 1)).toBe(true);
  });

  it("sealed answers stay inside LINE's limits for any query text", async () => {
    const world = await h.lineWorld(await h.viewModels()), random = h.rng(1953), pick = (list) => list[Math.floor(random() * list.length)];
    const subjects = ["NVDA", "$NVDA", "ＮＶＤＡ", "ZZEV", "2330", "00700", "6.HK", "Top20", "搜尋瓶頸股", "小型股", "雷達", "宏觀產業分析", "系統狀態", "選單",
      "期權", "瓶頸", "個股", "HBM", "查詢", "__proto__", "constructor", "toString", "<script>", "&#x1F600;", "😀", "字", "A", "0", "\u0000", "\u202e", "%", "\\", "\"", "{}"];
    const suffixes = ["", " 詳情", " 文字", " 期權", "期權", " 每週期權", " 每月期權 文字", " 公司分析", "?", "😀"];
    let cards = 0;
    for (let i = 0; i < Number(process.env.T3_CASES ?? 150); i++) {
      const words = random() < 0.5 ? [pick(subjects.slice(0, 18))] : Array.from({ length: 1 + Math.floor(random() * 3) }, () => pick(subjects).repeat(pick([1, 1, 1, 2, 40, 1500])));
      cards += await checkReply(world, i, words.join(pick(["", " ", "\n"])) + pick(suffixes));
    }
    expect(cards).toBeGreaterThan(10);
  }, T3_TIMEOUT);

  it("no single missing object breaks an answer", async () => {
    const world = await h.lineWorld(await h.viewModels());
    let user = 9000;
    for (const [key, value] of [...world.pub.values]) {
      world.pub.values.delete(key);
      for (const query of ["Top20", "NVDA", "系統狀態"]) {
        world.env.PUBLIC_CACHE = Object.create(world.pub); // a new binding starts with an empty cache
        await checkReply(world, user++, query);
      }
      world.pub.values.set(key, value);
    }
    expect(user).toBeGreaterThan(9020);
  }, T3_TIMEOUT);

  it("live answers stay inside LINE's limits for any provider payload", async () => {
    const random = h.rng(1954), pick = (list) => list[Math.floor(random() * list.length)];
    const number = () => pick([0, 1e-9, 0.0001, 0.5, 3, 100, 1e6, 1e12, 9e15, 1e21, -1, -5e12, 1e300]);
    const name = () => pick(["A", "", "Foo Bar Inc", "X".repeat(80), "Y".repeat(400), "字".repeat(200), "😀".repeat(100), "A&#39;B", "UNAVAILABLE"]);
    const now = h.NOW / 1e3, symbol = () => Array.from({ length: 4 }, () => pick([..."BCDFGHJKLMQVWXZ"])).join("");
    let fetcher;
    const world = await h.lineWorld({}, { V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: (input) => fetcher(input) });
    let cards = 0;
    for (let i = 0; i < Number(process.env.T3_CASES ?? 40); i++) {
      const days = pick([0, 1, 2, 30, 520]), base = Math.abs(number()) || 1;
      const closes = Array.from({ length: days }, () => pick([base, base, base * 1.1, base * 0.5, null]));
      const chart = { chart: { result: [{
        meta: { currency: pick(["USD", "GBp", "KRW", "IDR", "ILA", "ZZZ"]), longName: name(), shortName: name(), instrumentType: pick(["EQUITY", "ETF", "MUTUALFUND"]),
          fullExchangeName: name(), gmtoffset: -18000, regularMarketPrice: number(), regularMarketTime: now - 3600 },
        timestamp: closes.map((_, d) => now - (days - d) * 86400), indicators: { quote: [{ close: closes }], adjclose: [{ adjclose: closes }] } }] } };
      fetcher = async (input) => {
        const url = String(input);
        if (/chart/.test(url)) return Response.json(chart);
        if (!/timeseries/.test(url)) return new Response("{}", { status: 404 });
        const types = new URL(url).searchParams.get("type").split(",").filter(() => random() > 0.2);
        return Response.json({ timeseries: { result: types.map((t) => h.tsRow(t, [0, 1, 2, 3, 4, 5, 6, 7].map((q) =>
          [new Date(h.NOW - (8 - q) * 91 * 864e5).toISOString().slice(0, 10), number(), pick(["USD", "USD", "TWD"])]))) } });
      };
      const query = symbol() + pick(["", ".L", ".DE", ".JK", ".TO"]) + pick([" 詳情", " 文字", ""]); // a new name each time: no cache hit
      cards += await checkReply(world, i, query);
    }
    expect(cards).toBeGreaterThan(10);
  }, T3_TIMEOUT);
});
