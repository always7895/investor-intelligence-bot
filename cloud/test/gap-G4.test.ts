// @ts-nocheck
// Alarms to the owner: what needs a person arrives once by itself, what heals by itself stays silent.
import { readFileSync } from "node:fs";
import { describe, expect, it, vi } from "vitest";
import { sourceNews } from "../src/v213/card-extras";
import { HEARTBEAT_CRON, scheduledV342Sec } from "../src/v213/v342-line";
import worker from "../src/v213/v342-production-worker";
import * as h from "./test-harness";

const HOUR = 36e5, DAY = 24 * HOUR, T0 = Date.parse("2026-12-01T01:00:00Z"); // a slot: 09:00 in Taipei
const iso = (ms) => `${new Date(ms).toISOString().slice(0, 16)}Z`;
const minute = (ms) => iso(ms).slice(0, 16), second = (ms) => `${new Date(ms).toISOString().slice(0, 19)}Z`;
const taipei = (ms) => new Date(ms + 8 * HOUR).toISOString();

let model;
const world = async (extra = {}) => {
  const line = await h.lineWorld({}, { V21_HEARTBEAT_ALERT_ENABLED: "true", LINE_FREE_PUSH_POLICY: await h.pushPolicy(), ...extra });
  await h.pairOwner(line.env);
  const api = {}, pushes = [];
  h.lineApi(api);
  const line_me = globalThis.fetch;
  vi.stubGlobal("fetch", async (url, init) => {
    const reply = await line_me(url, init);
    if (String(url).endsWith("/message/push") && reply.status === 200) pushes.push({ at: Date.now(), text: JSON.parse(init.body).messages[0].text });
    return reply;
  });
  /** A publication: the pointer and the Top20 body carry the time, `body` the health rows. */
  const publish = async (at, body = {}) => {
    const kv = await h.sealedStore({ "v213:vm:top20:v1": { ...(model ??= await h.vmTop()), generated_at: second(at), hs: [["匯率", "ok", iso(at)]], ...body } });
    kv["snapshot:current"] = JSON.stringify({ ...JSON.parse(kv["snapshot:current"]), promoted_at: second(at) });
    line.pub.values.clear();
    for (const [key, value] of Object.entries(kv)) line.pub.values.set(key, value);
  };
  /** The timer at every :40; before(hour, at) may publish. */
  const run = async (hours, before = async () => {}, from = 0) => {
    const first = pushes.length;
    let last;
    for (let i = from; i < from + hours; i++) {
      const at = T0 + i * HOUR + 40 * 6e4;
      vi.setSystemTime(at);
      await before(i, at);
      last = await scheduledV342Sec(line.env, HEARTBEAT_CRON, at);
    }
    return Object.assign(pushes.slice(first), { last });
  };
  return { line, api, pushes, publish, run };
};
/** One publication every 8 h with the rows of that hour. */
const every8h = (w, rows, body = () => ({})) => async (i, at) => { if (i % 8 === 0) await w.publish(at - 35 * 6e4, { hs: rows(i, at - 35 * 6e4), ...body(i, at) }); };
const REVENUE = ["台股月營收", "fail", iso(T0 - 3 * DAY), "HTTP 403"];

describe("a source that does not come back", () => {
  it("is told once, again after a week, and its end in one line; nothing of it is written to KV", async () => {
    const w = await world(), writes = w.line.writes();
    const bad = await w.run(24 * 10, every8h(w, () => [REVENUE, ["匯率", "ok", iso(T0)], ["期權", "stale", iso(T0 - 60 * HOUR), "逾 12 小時沒更新"]]));
    expect(bad.map((p) => Math.floor((p.at - T0) / DAY))).toEqual([1, 8]);
    for (const part of ["台股月營收：HTTP 403，上次成功 11-28 09:00", "期權：逾 12 小時沒更新", "自動重試", "請確認主機開著"]) expect(bad[0].text).toContain(part);
    expect(bad[0].text).not.toContain("匯率");
    const good = await w.run(24 * 9, every8h(w, (i, at) => [["台股月營收", "ok", iso(at)], ["匯率", "ok", iso(at)], ["期權", "ok", iso(at)]]), 24 * 10);
    expect(good.map((p) => p.text.split("\n").slice(1))).toEqual([["已恢復：台股月營收、期權"]]);
    expect(w.line.writes()).toBe(writes);
  });

  it("speaks for data that are fetched every time but stand still, with the day it was first seen", async () => {
    const w = await world();
    const [first, ...more] = await w.run(24 * 3, every8h(w, (i, at) => [["其他市場股價", "stale", iso(at - HOUR), "英股停在 11-25 收盤"]]));
    expect(first.text).toContain("其他市場股價：英股停在 11-25 收盤，12-01 09:40 起");
    expect(more).toEqual([]);
  });

  it("speaks the next morning for a dead list and a frozen market, whatever time their row carries", async () => {
    // the row of a dead list has the time of another job, refreshed every day; Hong Kong is fetched at 23:20, fresh only in the 01:00 edition
    const rows = {
      dead: (at) => ["公司名稱", "stale", iso(at - 20 * HOUR), "11-26 起沒有回應：hkex-listed"],
      frozen: (at) => ["其他市場股價", "stale", iso(Math.floor((at - 15 * HOUR - 20 * 6e4) / DAY) * DAY + 15 * HOUR + 20 * 6e4), "港股停在 11-25 收盤"],
    };
    for (const row of Object.values(rows)) {
      const w = await world(), pushes = await w.run(24 * 5, every8h(w, (i, at) => [row(at)]));
      expect(pushes).toHaveLength(1);
      expect(pushes[0].at - T0).toBeLessThanOrEqual(34 * HOUR);
      expect(pushes[0].text).not.toMatch(/hkex-listed，/); // its reason has the day already, a second one would be that of another job
    }
  });

  it("waits for the morning and for LINE, and is not forgotten when a push fails", async () => {
    const w = await world();
    w.api.fault = "netQuota";
    const broken = await w.run(30, every8h(w, () => [REVENUE]));
    expect([broken.length, broken.last.alert]).toEqual([0, "alert_error:LINE_PUSH_PREFLIGHT_UNAVAILABLE"].map((x, i) => i ? expect.stringMatching(/^alert_error:/) : x));
    w.api.fault = undefined;
    const sent = await w.run(24, every8h(w, () => [REVENUE]), 30);
    expect(sent.map((p) => p.text.split("\n")[1])).toEqual(["・台股月營收：HTTP 403，上次成功 11-28 09:00"]);
    expect(Number(taipei(sent[0].at).slice(11, 13))).toBeGreaterThanOrEqual(9);
  });

  it("tells a review that ends soon at once, weekly until it is renewed, and the end itself", async () => {
    const w = await world(), end = 9 * 24;
    const rows = (i, at) => [i < end ? ["期權", "soon", iso(at), "使用權將於 2026-12-10 到期"] : ["期權", "fail", iso(at), "使用權已於 2026-12-10 到期"]];
    const all = await w.run(24 * 11, every8h(w, rows));
    expect(all.map((p) => Math.floor((p.at - T0) / DAY))).toEqual([0, 7, 10]);
    expect(all[0].text).toContain("期權：使用權將於 2026-12-10 到期\n到期或變更的項目要人工處理");
    expect(all.at(-1).text).toContain("使用權已於 2026-12-10 到期");
    expect(sourceNews([["期權", "soon", iso(T0)]], iso(T0), {}, T0).text).toMatch(/期權：即將到期\n到期或變更的項目要人工處理/); // the seal cuts long reasons
    const renewed = await w.run(48, every8h(w, (i, at) => [["期權", "ok", iso(at)]]), 24 * 11);
    expect(renewed.map((p) => p.text.split("\n")[1])).toEqual(["已恢復：期權"]);
  });
});

describe("what heals by itself stays silent", () => {
  it("three bad publications in a row, as on 2026-12-24 when Hong Kong was an hour late", async () => {
    const w = await world();
    const late = ["其他市場股價", "fail", iso(T0 - 14 * HOUR), "港股缺 11-30 收盤，失敗 1 次（逾時）"];
    expect(await w.run(24 * 4, every8h(w, (i, at) => [i < 24 ? late : ["其他市場股價", "ok", iso(at)]]))).toHaveLength(0);
  });

  it("another market late at every publication, each fetched the day before", async () => {
    const w = await world(), zh = ["日股", "歐股", "加股"];
    expect(await w.run(24 * 6, every8h(w, (i, at) => [["其他市場股價", "stale", iso(at - 27 * HOUR), `${zh[(i / 8) % 3]}缺收盤`]]))).toHaveLength(0);
  });

  it("a PC that is off every night: only the outage itself, never the old pool or the rows of the first publication", async () => {
    const w = await world();
    const day = async (i, at) => {
      if (i % 24 === 4) await w.publish(at - 6e5, { pst: minute(at - 16 * HOUR), hs: [["選股計算", "stale", iso(at - 16 * HOUR), "逾 8 小時沒更新"], ["新聞與公告", "stale", iso(at - 3 * DAY), "逾 12 小時沒更新"]] });
      if (i % 24 === 8) await w.publish(at - 6e5, { hs: [["選股計算", "ok", iso(at)], ["新聞與公告", "ok", iso(at)]] });
    };
    const pushes = await w.run(24 * 5, day, 4);
    expect(pushes.every((p) => p.text.startsWith("【排程中斷】"))).toBe(true);
    expect(pushes).toHaveLength(5);
  });

  it("a PC that comes back a few hours after the standby published, with yesterday's pool in its first publication", async () => {
    const w = await world(), pst = minute(T0 - 30 * 6e4), old = [["選股計算", "stale", `${pst}Z`, "逾 8 小時沒更新"]];
    await w.publish(T0);
    const pushes = await w.run(48, async (i, at) => {
      if (i === 20 || i === 25) await w.publish(at - 6e5, { pst, hs: old });
      if (i > 25 && i % 8 === 0) await w.publish(at - 6e5, { hs: [["選股計算", "ok", iso(at)]] });
    });
    expect(pushes.map((p) => p.text.slice(0, 6))).toEqual(["【排程中斷】"]);
  });

  it("one failed KV read", async () => {
    const w = await world(), get = w.line.pub.get.bind(w.line.pub);
    let failures = 1;
    w.line.pub.get = async (key, options) => { if (key === "snapshot:current" && failures-- > 0) throw new Error("KV GET failed: 500"); return get(key, options); };
    expect(await w.run(3, async (i, at) => { if (!i) await w.publish(at); })).toHaveLength(0);
  });
});

describe("the publication or the computation itself is the problem", () => {
  it("a pool that is not rebuilt while publications go on is told after a day", async () => {
    const w = await world(), old = T0 - 6e5;
    const pushes = await w.run(24 * 3, every8h(w, (i) => i < 9 ? [] : [["選股計算", "fail", iso(old), "逾 8 小時沒更新，失敗 20 次（逾時）"]], (i) => i < 9 ? {} : { pst: minute(old) }));
    expect(pushes).toHaveLength(1);
    expect(pushes[0].at - old).toBeLessThan(30 * HOUR);
    expect(pushes[0].text).toContain("選股計算：逾 8 小時沒更新，失敗 20 次（逾時），上次成功 12-01 08:50");
  });

  it("PC and standby both dead: after 9 h, again after 36 h because nobody took over, then every week", async () => {
    const w = await world();
    await w.publish(T0);
    const pushes = await w.run(24 * 15);
    expect(pushes.map((p) => Math.floor((p.at - T0) / HOUR))).toEqual([9, 36, 168, 336]);
    expect(pushes.map((p) => p.text.includes("雲端備援也沒有接手"))).toEqual([false, true, true, true]);
    expect(pushes[0].text).toContain("線上資料停在 12-01 09:00（台北），已 9 小時沒有更新");
  });

  it("a dead PC with a working standby is one outage, not a new one after each takeover, and its rows are not believed", async () => {
    const w = await world(), pst = minute(T0 - 30 * 6e4);
    await w.publish(T0);
    const never = [["台股月營收", "fail", null, "月營收：從未成功"], ["選股計算", "stale", `${pst}Z`, "逾 8 小時沒更新"]]; // the seed lacks that file
    const pushes = await w.run(24 * 14, async (i, at) => { if (i && i % 20 === 0) await w.publish(at - 6e5, { pst, hs: never }); });
    expect(pushes.length).toBeLessThanOrEqual(8); // it was 18
    expect(pushes.some((p) => p.text.includes("月營收"))).toBe(false);
    expect(pushes[1].text).toContain("線上的名單是 12-01 08:30（台北）算的");
  });

  it("a PC that collects but cannot publish: the standby's rows, true or not, are not told as failed sources", async () => {
    const w = await world();
    await w.publish(T0);
    const never = [["台股月營收", "fail", null, "月營收：從未成功"], ["新聞與公告", "fail", null, "交易所公告：從未成功"]]; // its seed is fresh, so the pool looks new
    const pushes = await w.run(24 * 7, async (i, at) => { if (i && i % 20 === 0) await w.publish(at - 6e5, { hs: never }); });
    expect(pushes.length).toBeGreaterThan(5);
    expect(pushes.every((p) => p.text.startsWith("【排程中斷】"))).toBe(true);
  });

  it("a missing pointer is told every day, not only five times", async () => {
    const w = await world();
    w.line.pub.values.clear();
    const pushes = await w.run(24 * 12);
    expect(new Set(pushes.map((p) => taipei(p.at).slice(0, 10))).size).toBeGreaterThanOrEqual(12);
  });

  it("a new pointer whose snapshot cannot be read, or without health rows, is a problem too", async () => {
    for (const [body, words] of [[undefined, "最新一份讀不到"], [{ hs: undefined }, "來源檢查沒有結果"]]) {
      const w = await world();
      const pushes = await w.run(60, async (i, at) => {
        if (i % 8) return;
        await w.publish(at, body);
        if (!body) for (const key of [...w.line.pub.values.keys()]) if (key.startsWith("blob:")) w.line.pub.values.delete(key);
      });
      expect(pushes).toHaveLength(1);
      expect(pushes[0].text).toContain(`線上資料：${words}`);
    }
  });
});

describe("the push path", () => {
  it("works from the real timer with the switches of the production template: one push, to the owner alone", async () => {
    const template = readFileSync(`${__dirname}/../wrangler.v342.production.template.toml`, "utf8");
    const vars = Object.fromEntries([...template.matchAll(/^([A-Z0-9_]+) = "([^"]*)"/gm)].map((m) => [m[1], m[2]]));
    expect([vars.V21_SCHEDULED_PUSH_ENABLED, vars.V21_HEARTBEAT_ALERT_ENABLED]).toEqual(["false", "true"]);
    expect(template).toContain(`"${HEARTBEAT_CRON}"`);
    const w = await world(vars), jobs = [], receivers = h.lineApi(w.api);
    await w.publish(T0);
    for (const cron of ["0 2 * * *", HEARTBEAT_CRON, "0 10 * * *", HEARTBEAT_CRON]) {
      vi.setSystemTime(T0 + 10 * HOUR);
      await worker.scheduled({ cron, scheduledTime: T0 + 10 * HOUR }, w.line.env, { waitUntil: (job) => jobs.push(job) });
      await Promise.all(jobs);
    }
    expect(receivers).toEqual([h.OWNER]);
  });

  it("通知狀態 asks LINE: it says what is left of the month, or why no alert can be sent", async () => {
    const w = await world({ LINE_FREE_PUSH_POLICY: undefined });
    vi.setSystemTime(h.NOW);
    const status = async () => (await w.line.post(worker, h.OWNER, "通知狀態")).text;
    expect(await status()).toContain("缺少有效的 LINE_FREE_PUSH_POLICY 設定");
    w.line.env.LINE_FREE_PUSH_POLICY = await h.pushPolicy();
    w.api.used = 7;
    expect(await status()).toContain("警報可以送達：LINE 本月已用 7 則。");
    for (const [change, words] of [[{ used: 200 }, "已用完"], [{ used: 200, limit: 500 }, "已用完"], [{ used: 100, limit: 100 }, "已用完"], [{ used: 0, limit: 200, fault: "mismatch" }, "不同，要更新設定"], [{ fault: "netInfo" }, "LINE 沒有正常回應"]]) {
      Object.assign(w.api, { fault: undefined }, change);
      expect(await status()).toContain(words);
    }
    expect(w.pushes).toEqual([]);
  });

  it("still sends when LINE changes the free plan or adds fields to its answers, and never beyond the smaller limit", async () => {
    for (const [limit, used, sent] of [[500, 0, 1], [100, 99, 1], [100, 100, 0], [500, 200, 0]]) {
      const w = await world(), get = globalThis.fetch;
      Object.assign(w.api, { limit, used });
      vi.stubGlobal("fetch", async (url, init) => {
        const reply = await get(url, init);
        return init.method === "GET" ? h.jres({ ...(await reply.json()), added: { by: "LINE" } }) : reply;
      });
      await w.publish(T0);
      expect(await w.run(12), `${used} of ${limit}`).toHaveLength(sent);
    }
  });

  it("the worst month stays far inside the 200 free messages: one source message a day by day, two pushes a day", async () => {
    const w = await world(), random = h.rng(405);
    const names = ["美股股價", "台股股價", "其他市場股價", "匯率", "期權", "SEC 申報", "台股月營收", "海外財報", "分析師預估", "新聞與公告", "產業與總經", "機構持股", "公司名稱", "選股計算"];
    const bad = Object.fromEntries(names.map((n) => [n, 0]));
    const pushes = await w.run(24 * 31, async (i, at) => {
      if (i % 8 && random() > 0.05) return;
      if (random() < 0.25) return; // a refused publication
      for (const n of names) if (random() < 0.12) bad[n] = bad[n] ? 0 : at - 3 * DAY;
      await w.publish(at - 6e5, { hs: names.map((n) => bad[n] ? [n, random() < 0.5 ? "fail" : "stale", iso(bad[n]), "逾時"] : [n, "ok", iso(at)]) });
    });
    const days = {}, sources = {};
    for (const p of pushes) {
      const day = taipei(p.at).slice(0, 10), hour = Number(taipei(p.at).slice(11, 13));
      days[day] = (days[day] ?? 0) + 1;
      if (!p.text.startsWith("【資料來源提醒】")) continue;
      sources[day] = (sources[day] ?? 0) + 1;
      expect(hour >= 9 && hour < 22).toBe(true);
    }
    expect(Math.max(...Object.values(sources))).toBe(1);
    expect(Math.max(...Object.values(days))).toBeLessThanOrEqual(2);
    expect(pushes.length).toBeGreaterThan(5);
    expect(pushes.length).toBeLessThanOrEqual(62);
  });
});

describe("sourceNews for any history of one source", () => {
  it("speaks for every outage of three days, never for one under a day, and ends only what it began", () => {
    const random = h.rng(4242);
    for (let round = 0; round < 300; round++) {
      let book = {}, open = 0, lastGood = T0, told = [], at = T0, state = "ok", began = 0;
      const outages = [];
      for (let slot = 0; slot < 90; slot++, at += 8 * HOUR) {
        if (random() < 0.15) {
          state = state === "ok" ? "fail" : "ok";
          if (state === "fail") outages.push({ began: at, end: Infinity }); else outages.at(-1).end = at;
        }
        if (state === "ok") lastGood = at;
        for (let hour = 0; hour < 8; hour++) {
          const now = at + hour * HOUR, news = sourceNews([["匯率", state, iso(lastGood), state === "ok" ? "" : "逾時"]], new Date(at).toISOString(), book, now);
          if (/・匯率/.test(news.text)) { expect(state).toBe("fail"); told.push(now); open++; }
          if (/已恢復/.test(news.text)) { expect([state, open > 0]).toEqual(["ok", true]); open = 0; }
          book = JSON.parse(JSON.stringify(news.text ? news.told : news.seen));
        }
      }
      for (let i = 1; i < told.length; i++) expect(told[i] - told[i - 1]).toBeGreaterThanOrEqual(7 * DAY);
      for (const { began: from, end } of outages) {
        const inside = told.some((t) => t >= from && t < end), recent = told.some((t) => t < from + 3 * DAY && t > from - 7 * DAY);
        if (end - from <= DAY) expect(inside).toBe(false);
        if (Math.min(end, at) - from > 3 * DAY) expect(inside || recent).toBe(true);
      }
    }
  });
});
