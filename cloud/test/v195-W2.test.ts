// @ts-nocheck
import { describe, expect, it, vi } from "vitest";
import { flexToText } from "../src/line-messages";
import catalog from "../../config/bottleneck-search-catalog-v1.json";
import { liveBudget } from "../src/v213/global-live";
import { LIVE_BREAKER, parseQuery, sha256Hex } from "../src/v213/shared-kit";
import { EVICT_REASON_ZH, buildV342Top20Messages, v342QueryKind } from "../src/v213/v342-sec-growth";
import { HEARTBEAT_CRON, V213BroadcastDedupe, deleteTenantData, getOwnerPushTarget, scheduledV342Sec, storeOwnerPairing } from "../src/v213/v342-line";
import worker from "../src/v213/v342-production-worker";
import { buildBottleneckTopicMessages, buildCompanyUxMessages, buildTop20UxBubbles, parseV345Top20ViewModel, radarText } from "../src/v213/v352-ux";
import * as h from "./test-harness";

const HOUR = 36e5;
const kind = (text) => v342QueryKind(parseQuery(text));
const cards = async () => {
  const doc = await h.vmTop();
  return (extra = {}) => parseV345Top20ViewModel({ ...structuredClone(doc), ...extra }, doc.report_sha256, h.NOW);
};
const usCard = (extra = {}) => ({
  ticker: "MU", state: "SEC_10K_TWO_YEAR_BOUND", price_state: "NO_QUOTE", has_option_card: false, option_shard: null,
  name_zh: ["美光科技", "ZHWIKI"], rank: 4, score: 78, original_layer: "memory", annual_revenue_usd: 6e9, prior_annual_revenue_usd: 5e9,
  revenue_yoy: 0.2, net_income_margin: 0.1, filed: "2026-11-01", period_end: "2026-10-01", ...extra,
});
const companyMessages = (card) => buildCompanyUxMessages(card, h.GENERATED, h.GENERATED, {});
const companyText = (card) => h.textOf(companyMessages(card));
const plain = (messages) => flexToText(messages).map((m) => m.text).join("\n");
const dailyChart = (currency, close, longName) => ({ chart: { result: [{ meta: { currency, gmtoffset: 28800, longName }, timestamp: [h.NOW / 1e3 - 86400, h.NOW / 1e3 - 3600], indicators: { quote: [{ close: [close, close] }] } }] } });
const filing = (n) => `1/${String(n).padStart(18, "0")}/a.htm`;

describe("cards say what the numbers are", () => {
  it("Top20 cover: the rule check is a revenue-growth spread, never a return", async () => {
    const vm = (await cards())({ r5: { oos: [7.3, 7] } });
    const cover = h.textOf(buildTop20UxBubbles(vm, {})[0]);
    for (const part of ["未來四季營收成長差（測試期 7 季）", "+7.3 個百分點", "不是股價報酬"]) expect(cover).toContain(part);
    expect(cover).not.toMatch(/超額|年化|\+7\.3%/);
  });

  it("the same-day count is the number of different accessions, for any mix of duplicates", () => {
    const random = h.rng(195);
    for (let round = 0; round < 200; round++) {
      const picks = Array.from({ length: 1 + Math.floor(random() * 5) }, () => 1 + Math.floor(random() * 3));
      const different = new Set(picks).size;
      const text = companyText(usCard({ dc: { k8: picks.map((n) => ["2026-11-02", "2.02", filing(n)]) } }));
      if (different > 1) expect(text).toContain(`同日 ${different} 件`);
      else expect(text).not.toContain("同日");
    }
  });

  it("only a real at-the-market program gets the ATM tag", () => {
    const shelf = ["S-3ASR", "2026-11-05", filing(1), null];
    const text = companyText(usCard({ dc: { atm: { sh: shelf, p: ["2026-11-04", filing(2), 0, null] } } }));
    expect(text).toContain("424B5 發行補充說明書（非 ATM，可能為債券）");
    expect(text).not.toMatch(/"ATM"|增發/);
    expect(companyText(usCard({ dc: { atm: { p: ["2026-11-04", filing(2), 1, 5e8] } } }))).toContain('"ATM"');
  });

  it("the count of filings and news stands in one line below the events", () => {
    expect(companyText(usCard({ dc: { hm: ["2026-11-02", 7, 3, 1] } }))).toContain("近 7 天申報與新聞：7 則、3 個來源");
  });

  it("the Top20 card headlines the earnings release, not a newer shelf registration", async () => {
    const vm = (await cards())();
    const dc = { k8: [["2026-11-01", "2.02", filing(1)]], atm: { sh: ["S-3ASR", "2026-11-05", filing(2), null] } };
    const ticker = vm.rows[0].ticker;
    vm.gt20 = { v: 1, asof: "2026-11-20", cov: [1, 1, 1, 1, 1], mkts: { US: 1 }, rows: [[1, ticker, "US", 0.5, "BOTTLENECK_THESIS", "NONE", null, "AI"]] };
    const front = h.textOf(buildTop20UxBubbles(vm, { cards: { [ticker]: { ...usCard({ ticker, rank: 1 }), dc } } })[2]);
    expect(front).toContain("財報發布");
    expect(front).not.toContain("S-3ASR");
  });

  it("names the fiscal year, the list, the RPO scope and the prepaid clause", () => {
    const mx = { roic: [20, "2026-09-30", "2026-11-04"], pc: [0.9, "2025-12-31", "2026-02-19"] };
    const sr = { ar: "HARDWARE_SUPPLY_BOTTLENECK", th: "SUPPLY_BOTTLENECK", ec: "NONE", ord_now: ["RPO $13.3M", "SUPPORTED"] };
    const text = plain(companyMessages(usCard({ mx, sr })));
    for (const part of ["淨利率 10.0%（FY2026）", "SEC #4", "RPO $13.3M｜多不含一年內合約", "預收款截至 2025-12，其後未申報"]) expect(text).toContain(part);
    expect(companyText(usCard({ sr: { ...sr, ord_now: ["合約負債 $5M", "SUPPORTED"] } }))).not.toContain("一年內合約");
  });

  it("borrowed and company-disclosed order shares read differently", () => {
    expect(catalog.ts_ui.ord_note[3]).toBe("RPO 已簽約，12M 比例借同業中位");
    expect(catalog.ts_ui.ord_note[1]).toBe("既有 RPO 12M 可認列（已簽約）");
  });

  it("radar rank appears only on the radar card; gross margin claims no period", async () => {
    const items = { "323350.KQ": ["R", 3, 81.4, 1.58, 0.345, "AI"] };
    const vm = (await cards())({ bnk: { v: 1, asof: "2026-11-20", items } });
    const topic = h.textOf(buildBottleneckTopicMessages("dynamic", vm));
    expect(topic).toContain("雷達");
    expect(topic).toContain("毛利 34.5%");
    expect(topic).not.toMatch(/雷達 #|單季毛利/);
  });

  it("radar warning flag marks only the flagged rows and explains itself", async () => {
    const row = (rank, symbol) => [rank, symbol, "US", 100, 0.5, 80, "S", "AI"];
    const radar = { v: 1, asof: "2026-11-20", rows: [row(1, "CRON"), row(2, "DCTH")] };
    const plain = radarText((await cards())({ rdr: radar }).rdr);
    const flagged = radarText((await cards())({ rdr: { ...radar, w: { CRON: 1 } } }).rdr);
    expect(plain).not.toContain("警訊");
    expect(flagged).toMatch(/#1 CRON（警訊）/);
    expect(flagged).not.toMatch(/DCTH（警訊）/);
    expect(flagged).toContain("警訊＝財報品質風險旗標");
  });

  it("Top20 text and eviction wording match how the list is made", () => {
    const text = h.textOf(buildV342Top20Messages(h.REPORT));
    expect(text).toContain("排序同全球動態觀察池指標");
    expect(text).not.toMatch(/產業層|只用 SEC 年度|無報價/);
    expect(EVICT_REASON_ZH.OUTSCORED).toBe("席次由指標值更高者取代");
  });
});

describe("sealed facts and the live card agree", () => {
  const days = ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"];
  // Yahoo leaves out the year-ago quarter: only the fiscal years give a growth rate (-2.7%)
  const rows = [
    h.tsRow("annualTotalRevenue", [["2024-12-31", 1000], ["2025-12-31", 973]]),
    h.tsRow("quarterlyTotalRevenue", days.slice(1).map((day, i) => [day, 250 + 80 * i])),
  ];
  const fetchFn = h.fakeFetch([[/chart\/2330\.TW/, dailyChart("TWD", 100, "TSMC")], [/timeseries/, { timeseries: { result: rows } }]]).fn;

  it("uses the sealed quarterly growth and fills name, industry and margin on the first card", async () => {
    const as_of = "2026-11-22";
    const objects = {
      ...(await h.viewModels()),
      "v213:vm:company-deep:v1": { schema: "V351_COMPANY_DEEP_VIEW_MODEL_V1", as_of, cards: { "2330.TW": { mkt: "TW", px: [100, "TWD", as_of] } } },
    };
    objects["v213:vm:top20:v1"].bnk = { v: 1, asof: "2026-11-20", items: { "2330.TW": ["P", null, 63.6, 1.135, 0.658, "AI"] } };
    const env = await h.envOf(objects, { V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetchFn });
    const [sealed, ...live] = await h.ask(env, "2330.TW");
    for (const part of ["+114%", "65.8%", "Serenity 檢核", "中", "CoWoS"]) expect(h.textOf(sealed)).toContain(part);
    expect(h.textOf(sealed)).not.toMatch(/細分產業|即時報價來源暫不可用|63\.6/);
    expect(plain(live)).toMatch(/營收 YoY\n\+114%\n最近一季對去年同季/);
    expect(plain(live)).toContain("成長：高（最新季 YoY +114%");
  });
});

describe("commands", () => {
  it("brackets and exclamation marks around a code or name are ignored", () => {
    for (const [name, code] of [["台積電", "2330"], ["聯鈞", "3450"]])
      for (const text of [`${name}(${code})`, `${name}（${code}）`, `${code}(${name})`, `(${code})`, `「${code}」!`]) {
        expect(kind(text), text).toMatchObject({ kind: "bare" });
        expect(kind(text).ticker).toContain(code);
      }
    expect(kind("大成鋼(2027)")).toEqual({ kind: "name", ticker: "大成鋼" }); // 2027 could be a year
    for (const text of ["「NVDA」", "NVDA!", "NVDA～"]) expect(kind(text), text).toMatchObject({ kind: "bare", ticker: "NVDA" });
  });

  it("English company names of two to four words are looked up; sentences are not", async () => {
    for (const text of ["Texas Instruments", "Bank of America", "Super Micro Computer"]) expect(kind(text), text).toMatchObject({ kind: "name" });
    for (const text of ["what stock should I buy", "a b c d e f"]) expect(kind(text), text).toBeNull();
    expect(await h.ask(await h.envOf(), "hello world")).toBeNull();
  });

  it("宏觀 opens the macro page; 個股 宏觀 still means the stock", async () => {
    const env = await h.envOf();
    const home = h.textOf(await h.ask(env, "宏觀產業分析"));
    for (const text of ["宏觀", "宏观", "宏觀產業", "宏观产业分析", "宏觀總覽", "宏觀產業總覽"]) expect(h.textOf(await h.ask(env, text)), text).toBe(home);
    expect(kind("個股 宏觀")).toMatchObject({ kind: "company", ticker: "宏觀" });
  });

  it("a Taiwan code typed with the wrong board suffix opens the listed one", async () => {
    const twse = [{ "公司代號": "2330", "公司簡稱": "台積電", "公司名稱": "台積電" }];
    const tpex = [{ SecuritiesCompanyCode: "3324", CompanyName: "雙鴻科技", CompanyAbbreviation: "雙鴻" }];
    const fetchFn = h.fakeFetch([[/chart\/3324\.TWO/, dailyChart("TWD", 759, "Auras")], [/openapi\.twse/, twse], [/tpex/, tpex]]).fn;
    const env = await h.envOf({}, { V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetchFn });
    expect(h.textOf(await h.ask(env, "3324.TW"))).toContain("3324.TWO");
    expect(h.textOf(await h.ask(env, "0050.TW"))).toContain("查無「0050.TW」");
  });
});

describe("owner access and alerts", () => {
  const pairing = async (code) => ({ V21_OWNER_PAIRING_ENABLED: "true", V21_OWNER_PAIRING_CODE_HASH: await sha256Hex(code) });
  const honourTtl = (kv) => {
    const expiry = new Map(), get = kv.get.bind(kv), put = kv.put.bind(kv);
    kv.put = async (key, value, options) => (options?.expirationTtl ? expiry.set(key, Date.now() + options.expirationTtl * 1e3) : expiry.delete(key), put(key, value));
    kv.get = async (key, type) => (expiry.get(key) <= Date.now() ? null : get(key, type));
  };

  it.each(["owner_only", "all_friends"])("a used code stays dead and a new one pairs after 取消配對 (%s)", async (mode) => {
    for (const legacyFlag of [false, true]) {
      const line = await h.lineWorld({}, { V213_LINE_ACCESS_MODE: mode, ...(await pairing("FIRSTCODE1")) });
      const send = async (text) => {
        vi.setSystemTime(Date.now() + 6e4); // stay under the guesses-per-minute limit
        return (await line.post(worker, h.OWNER, text)).text;
      };
      expect(await send("配對 FIRSTCODE1")).toContain("通知已安全配對");
      if (legacyFlag) line.sec.values.set("v21:owner-pairing-code-used", "used");
      await send("取消配對");
      expect(await send("配對 FIRSTCODE1")).toContain("一次性配對碼已使用");
      Object.assign(line.env, await pairing("SECONDCODE2"));
      expect(await send("配對 SECONDCODE2")).toContain("通知已安全配對");
      expect((await getOwnerPushTarget(line.env)).lineUserId).toBe(h.OWNER);
    }
  });

  it("a pairing made after a data deletion outlives the 24 h epoch key; a racing deletion still wins", async () => {
    const line = await h.lineWorld(), tenant = await h.tenantOf(h.OWNER);
    honourTtl(line.sec);
    await deleteTenantData(line.env, tenant);
    await h.pairOwner(line.env);
    vi.setSystemTime(h.NOW + 100 * HOUR);
    expect((await getOwnerPushTarget(line.env))?.lineUserId).toBe(h.OWNER);

    const race = await h.lineWorld(), put = race.priv.put.bind(race.priv);
    await deleteTenantData(race.env, tenant);
    let raced = false;
    race.priv.put = async (key, value) => {
      await put(key, value);
      if (!raced) raced = true, await deleteTenantData(race.env, tenant);
    };
    await expect(storeOwnerPairing(race.env, tenant, h.OWNER)).rejects.toThrow("EPOCH_CHANGED");
    expect(await getOwnerPushTarget(race.env)).toBeNull();
  });

  it("five wrong codes in a minute block even the right one until the next minute", async () => {
    const line = await h.lineWorld({}, await pairing("PAIRCODE123"));
    vi.setSystemTime(h.NOW + 7 * HOUR);
    const send = async (code) => String((await line.post(worker, h.OWNER, "配對 " + code)).text);
    for (let i = 0; i < 5; i++) expect(await send("WRONGCODE" + i)).toContain("配對碼無效");
    expect(await send("PAIRCODE123")).not.toContain("通知已安全配對");
    vi.setSystemTime(h.NOW + 7 * HOUR + 6e4);
    expect(await send("PAIRCODE123")).toContain("通知已安全配對");
  });

  it("with KV down the owner still gets 12 answers a minute, not more", async () => {
    const line = await h.lineWorld();
    await h.pairOwner(line.env);
    vi.setSystemTime(h.NOW + 9 * HOUR);
    line.sec.put = line.priv.put = async () => { throw new Error("KV put() limit exceeded"); };
    let answered = 0;
    for (let i = 0; i < 15; i++) if (!(await line.post(worker, h.OWNER, "選單")).text.includes(catalog.copy.rate)) answered++;
    expect(answered).toBe(12);
  });

  it("通知狀態 tells the owner, and only the owner, that alerts cannot be sent", async () => {
    const line = await h.lineWorld();
    await h.pairOwner(line.env);
    const status = async (user) => (await line.post(worker, user, "通知狀態")).text;
    expect(await status(h.OWNER)).toContain("警報目前送不出去");
    expect(await status(h.FRIEND)).not.toContain("警報");
    line.env.LINE_FREE_PUSH_POLICY = await h.pushPolicy();
    h.lineApi();
    expect(await status(h.OWNER)).not.toContain("警報目前送不出去");
  });

  it("an admin request body is read only up to its limit", async () => {
    const line = await h.lineWorld({}, { V21_SYNC_HMAC_SECRET: "x".repeat(40), V21_MAX_SYNC_BODY_BYTES: "4096" });
    let sent = 0;
    const body = new ReadableStream({ pull(c) { sent++ < 500 ? c.enqueue(new Uint8Array(1024)) : c.close(); } });
    const headers = { "x-ii-v21-timestamp": String(Math.floor(h.NOW / 1e3)), "x-ii-v21-nonce": "a".repeat(32), "x-ii-v21-signature": "0".repeat(64) };
    const reply = await worker.fetch(new Request("https://w.test/v213/admin/test-push", { method: "POST", duplex: "half", body, headers }), line.env, {});
    expect([reply.status, (await reply.json()).code]).toEqual([401, "V21_SYNC_BODY_TOO_LARGE"]);
    expect(sent).toBeLessThan(10);
  });

  it("one webhook call stays under 50 fetches however many events it carries", async () => {
    for (const events of [1, 2, 5, 20]) {
      LIVE_BREAKER.clear();
      const line = await h.lineWorld({}, { V342_GLOBAL_LIVE_ENABLED: "true" });
      let fetches = 0;
      vi.stubGlobal("fetch", async () => (fetches++, h.jres({})));
      delete line.env.LINE_REPLY_FETCH;
      const texts = ["TSLA 每月期權", "SAP.DE", "2330.TW 每月期權", "VOD.L", "MU 每週期權"];
      const body = JSON.stringify({
        events: Array.from({ length: events }, (_, i) => ({
          type: "message", webhookEventId: `b${i}`, timestamp: Date.now(), source: { type: "user", userId: h.lineUser(String(i % 10)) },
          replyToken: `r${i}`, message: { id: `m${i}`, type: "text", text: texts[i % 5] },
        })),
      });
      const jobs = [];
      await worker.fetch(new Request("https://w.test/webhook", { method: "POST", headers: { "x-line-signature": h.signLine(body) }, body }), line.env, { waitUntil: (job) => jobs.push(job) });
      await Promise.all(jobs);
      expect(fetches, `${events} events`).toBeLessThan(50);
      expect(fetches).toBeGreaterThanOrEqual(events);
    }
  });

  const alertWorld = async () => {
    const line = await h.lineWorld({}, { V21_HEARTBEAT_ALERT_ENABLED: "true", LINE_FREE_PUSH_POLICY: await h.pushPolicy() });
    await h.pairOwner(line.env);
    const api = {}, sent = h.lineApi(api);
    const check = async (hour) => {
      vi.setSystemTime(h.NOW + hour * HOUR);
      return (await scheduledV342Sec(line.env, HEARTBEAT_CRON, h.NOW + hour * HOUR)).alert;
    };
    return { line, api, sent, check };
  };

  it("an outage alert survives any failed first hours and is then sent exactly once", async () => {
    const random = h.rng(1951);
    for (let round = 0; round < 8; round++) {
      const { api, sent, check } = await alertWorld();
      const failures = Math.floor(random() * 3);
      let hour = 12;
      for (let i = 0; i < failures; i++) {
        api.fault = ["netInfo", "netQuota", "netPush", "push500"][Math.floor(random() * 4)];
        expect(await check(hour++)).toMatch(/^alert_error:/);
      }
      api.fault = undefined;
      const later = [];
      for (const wait of [0, 1, 1, 1, 6, 6, 3]) later.push(await check((hour += wait)));
      expect(sent.length).toBe(1);
      expect(later.filter((state) => state === "alert_sent").length).toBe(1);
      expect(later.at(-1)).toBe("alert_duplicate");
    }
  });

  it("a push LINE accepted is not repeated when only the receipt fails", async () => {
    const { line, sent, check } = await alertWorld();
    const namespace = line.env.V213_BROADCAST_DEDUPE, get = namespace.get;
    let failed = false;
    namespace.get = (id) => ({
      fetch: async (url, init) => {
        if (!failed && JSON.parse(init.body).action === "complete") { failed = true; throw new Error("Network connection lost."); }
        return get(id).fetch(url, init);
      },
    });
    await check(12);
    expect(sent.length).toBe(1);
    for (let hour = 13; hour < 34; hour += 4) expect(await check(hour)).toBe("alert_duplicate");
    expect(sent.length).toBe(1);
  });

  it("release needs the pending claim's own token and cannot undo sent or unknown", async () => {
    const world = h.doNamespace(V213BroadcastDedupe);
    for (const end of ["complete", "uncertain", null]) {
      const object = world.get(String(end));
      const send = (action, token) => object.fetch("https://d.test", { method: "POST", body: JSON.stringify({ action, token }) }).then((r) => r.json());
      expect(await send("claim", "one")).toMatchObject({ claimed: true });
      if (end) await send(end, "one");
      expect(await send("release", "two")).toEqual({ error: "CLAIM_MISMATCH" });
      expect(await send("release", "one")).toEqual(end ? { error: "CLAIM_MISMATCH" } : { released: true });
      expect((await send("claim", "three")).claimed).toBe(!end);
    }
  });
});

describe("sealed text age and live breaker", () => {
  it("the Top20 text answers up to 168 h and not after", async () => {
    const env = await h.envOf();
    const answers = [];
    for (const age of [167.9, 168.1]) {
      vi.setSystemTime(Date.parse(h.GENERATED) + age * HOUR);
      answers.push(h.textOf(await h.ask(env, "Top20 文字")));
    }
    expect(answers[0]).toContain("年度營收 YoY");
    expect(answers[1]).not.toContain("年度營收 YoY");
  });

  it("the live breaker opens only after three failures in a row", async () => {
    LIVE_BREAKER.clear();
    let status = 0;
    const fetchOnce = liveBudget({ V342_GLOBAL_LIVE_ENABLED: "true" }, async () => new Response("", { status }));
    for (status of [500, 429, 200, 503, 500, 200, 500, 500, 500]) await fetchOnce("https://h.test/");
    await expect(fetchOnce("https://h.test/")).rejects.toThrow("LIVE_SKIPPED");
    LIVE_BREAKER.clear();
  });
});
