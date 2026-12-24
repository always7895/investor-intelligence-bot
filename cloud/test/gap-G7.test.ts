// @ts-nocheck
import { describe, expect, it, vi } from "vitest";
import { buildLiveGlobalCompanyMessages, liveOptionCycle } from "../src/v213/global-live";
import { bsPriceDelta, buildCoveredCallMessages } from "../src/v213/options-products";
import actions from "../../config/corporate-actions-v1.json";
import { closeZh } from "../src/v213/shared-kit";
import { buildBottleneckTopicMessages, buildCompanyCardFromViewModel, buildSecTop20Messages, buildTop20FlexFromViewModel, gt20Text, radarBubbles } from "../src/v213/v352-ux";
import { GENERATED, NOW, ask, chart, envOf, fakeFetch, jres, optionsDoc, stubCaches, textOf, vmCo, vmTop, yahooAuth } from "./test-harness";

const live = (status) => ({ V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: async () => jres({}, status) });
const day = (back) => new Date(NOW - back * 864e5).toISOString().slice(0, 10);

describe("weekly options", () => {
  it("a week that is listed but fails the rules is not called missing", async () => {
    const doc = optionsDoc(), reasons = { cc: "a", csp: "b", collar: "c" };
    doc.options.NVDA.weekly = { unavailable: "本到期日三種期權策略均未符合條件", strategy_reasons: reasons };
    let env = await envOf({ "v213:options:v2": doc });
    for (const text of ["NVDA 每週期權", "NVDA 期權"]) {
      const answer = textOf(await ask(env, text));
      expect(answer).toContain("此標的有週選，但沒有組合通過篩選");
      expect(answer).toContain("每月期權（週選未通過篩選）");
      expect(answer).not.toMatch(/本檔無週選|無近兩週到期/);
    }
    delete doc.options.NVDA.weekly.strategy_reasons;
    env = await envOf({ "v213:options:v2": doc });
    expect(textOf(await ask(env, "NVDA 每週期權"))).toContain("此標的無近兩週到期之週選合約");
    for (const reason of ["期權鏈讀取失敗", "所選到期報價未通過驗證", "是否上市尚無法驗證"]) { // nobody knows then whether there is a week
      doc.options.NVDA.weekly = { unavailable: reason };
      const answer = textOf(await ask(await envOf({ "v213:options:v2": doc }), "NVDA 每週期權"));
      expect(answer, reason).toContain("無可用週選");
      expect(answer, reason).not.toMatch(/本檔無週選|無近兩週到期/);
    }
  });
});

describe("a live source that does not answer", () => {
  const eod = { schema: "v213-taifex-eod-v1", trade_date: GENERATED.slice(0, 10), generated_at: GENERATED, symbols: { "2454.TW": { contract: "DVO", expiries: [{ e: "203012", oi: [42, 17], c: [[1050, 10, 400, 30]], p: [[950, 8, 300, 20]] }] } } };

  it("is named for an English company name and beside the option card that stands in", async () => {
    const env = await envOf({ "v213:taifex-eod:v1": eod }, live(429));
    expect(textOf(await ask(env, "Volvo Group"))).toContain("「Volvo Group」的即時公開報價來源暫時無回應");
    const answer = textOf(await ask(await envOf({ "v213:taifex-eod:v1": eod }, live(429)), "聯發科"));
    expect(answer).toContain("暫時無回應");
    expect(answer).toContain("DVO");
  });

  it("that refuses is not answered with: no such listing", async () => {
    for (const status of [401, 403, 429, 500, 503]) for (const name of ["ZZTOP", "0700.HK"]) {
      const answer = textOf(await ask(await envOf({}, live(status)), name));
      expect(answer, `${status} ${name}`).toContain("暫時無回應");
      expect(answer).not.toContain("查無");
    }
    const page = { V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: async () => new Response("<html>consent</html>") };
    expect(textOf(await ask(await envOf({}, page), "ZZTOP"))).toContain("暫時無回應");
  });

  it("is on the status card", async () => {
    const status = async (more) => textOf(await ask(await envOf({}, more), "系統狀態"));
    expect(await status(live(403))).toContain("目前無回應（Yahoo）");
    expect(await status({ ...live(200), GLOBAL_LIVE_FETCH: async () => jres(chart(15.7)) })).toContain("啟用（Yahoo");
    expect(await status({})).toContain("停用");
  });

  it("is not blamed when it answers that it does not know the name", async () => {
    const env = await envOf({ "v213:taifex-eod:v1": eod }, live(404));
    expect(textOf(await ask(env, "Volvo Group")) ?? "").not.toContain("暫時無回應");
    expect(textOf(await ask(env, "ZZTOP"))).toContain("查無「ZZTOP」");
    expect(textOf(await ask(env, "聯發科"))).not.toContain("暫時無回應");
  });
});

describe("live company card", () => {
  const eq = { sym: "030200.KS", name: "KT Corporation", ccy: "KRW", type: "EQUITY", exch: "KSE", px: 50100, d1: null, r6: null, r1: null, r2: null, r2s: null, listed: null, hi52: null, lo52: null, hv20: null, hv60: null, acuteBreak: null, splits: [], fin: null, edge: null };
  const card = (more, meta) => textOf(buildLiveGlobalCompanyMessages({ ...eq, date: day(1), ...more }, meta));

  it("says that a security has had no new close for weeks", () => {
    expect(card({ date: day(70) })).toContain("已 70 天沒有新收盤價");
    for (const back of [0, 1, 4, 11]) expect(card({ date: day(back) })).not.toContain("沒有新收盤價"); // the Chinese New Year break is ten days
    expect(card({ date: null })).toContain("日期未提供");
  });

  it("prefers a name the owner can read", () => {
    expect(card({}, { zh: "케이티" })).toContain("KT Corporation（030200.KS）");
    expect(card({ name: null }, { zh: "케이티" })).toContain("케이티（030200.KS）");
    expect(card({}, { zh: "韓國電信" })).toContain("韓國電信（030200.KS）");
  });
});

describe("sealed lists", () => {
  const old = "2026-12-24T06:35", gt20 = { asof: "2026-12-23", rows: [[1, "MU", "US", 3.66, "BOTTLENECK_THESIS", "NONE", null, "記憶體"]], names: { MU: "美光科技" }, pst: old };
  const vm = { pst: old, gt20, x: {}, rows: [], rdr: { asof: "2026-12-23", rows: [], pst: old }, bnk: { asof: "2026-12-23", items: { MU: ["T", 1, 82, 3.66, 0.867, "C"], "440110.KQ": ["P", 8, 78, 4.6, 0.515, "半導體製造"] } } };

  it("the text list and the topic cards carry the warning of a pool that stopped", () => {
    for (const answer of [gt20Text(vm), buildBottleneckTopicMessages("memory", vm), buildBottleneckTopicMessages("memory", vm, true)]) expect(textOf(answer)).toContain(`觀察池逾時（最後更新 ${old}）`);
    const fresh = { ...vm, pst: undefined, gt20: { ...gt20, pst: undefined } };
    for (const answer of [gt20Text(fresh), buildBottleneckTopicMessages("memory", fresh)]) expect(textOf(answer)).not.toContain("觀察池逾時");
  });

  it("the margins say which quarters they cover", () => {
    const note = "毛利：美股為最新一季，其他為近四季";
    expect(textOf(buildBottleneckTopicMessages("memory", vm))).toContain(note);
    expect(textOf(radarBubbles(vm.rdr, vm))).toContain(note);
  });

  it("every row of the SEC list has its latest quarter or a dash", async () => {
    const top = await vmTop(), co = await vmCo(), [first, second] = top.rows.map((r) => r.ticker);
    co.cards[first].dc = { yoy: 0.555 };
    const answer = textOf(await ask(await envOf({ "v213:vm:top20:v1": top, "v213:vm:company:v1": co }), "SEC Top20"));
    expect(answer).toContain("最新季 +55.5%");
    expect(answer.match(/最新季 /g)).toHaveLength(20);
    expect(textOf(buildSecTop20Messages(top))).toContain("最新季 —");
    expect(second).toBeTruthy();
  });

  it("the order estimate of the list is on the company card too", async () => {
    const co = await vmCo(), [symbol] = Object.keys(co.cards), as_of = GENERATED.slice(0, 10), pair = [0, 1];
    co.cards[symbol].estimate_ladders = { schema: "estimate-ladders-v1", as_of, cov: { rev: pair, ord: pair, px: pair }, rev: { lv: null, reason: "x" }, px: { v: null, reason: "x" }, ord: { lv: 4, label: "預收款/合約負債(不是訂單)", ccy: "USD", m12: 2e9, m6: 1e9, as_of, band: { pct: null, n: 0, h: "1Q" } } };
    const card = (facts) => textOf(buildCompanyCardFromViewModel(co, symbol, { ux: { vm: { x: { [symbol]: facts }, rows: [] } } }));
    expect(card({ o12: 49.6, oB: "V", oA: [51.5e9, "USD"] })).toContain("[推論] US$ 51.5B｜隨營收推估 +49.6%，非已簽約");
    expect(card({ o12: 87.5, oB: "V" })).toContain("[推論] 隨營收推估 +87.5%，非已簽約");
    expect(card({ o12: null })).toContain("無獨立預估");
  });
});

it("the amount of a holding that was sold is not shown as today's holding", async () => {
  const co = await vmCo(), [symbol] = Object.keys(co.cards), text = (f13) => { co.cards[symbol].dc = { f13 }; return textOf(buildCompanyCardFromViewModel(co, symbol, {})); };
  expect(text(["2026-09-30", "EXIT", -1, 5573819392])).toContain("清倉前（上一季末）US$ 5.57B");
  expect(text(["2026-09-30", "TRIM", -0.9579, 182688450])).toContain("變動 -95.8%｜US$ 183M");
});

it("the three products without an English word have one", async () => {
  const env = await envOf();
  for (const [en, zh] of [["macro", "宏觀產業分析"], ["system status", "系統狀態"], ["Track Record", "選股成績"]]) expect(textOf(await ask(env, en))).toBe(textOf(await ask(env, zh)));
});

it("the expected close of every recorded deal reads as Chinese", () => {
  for (const { expected_close: text } of actions.entries) if (text) expect(closeZh(text)).not.toMatch(/[A-Za-z]/);
  expect(["first half of calendar year 2028", "second half of calendar year 2027", "mid calendar year 2027", "fourth quarter of 2027", "2027-08-22"].map(closeZh)).toEqual(["2028 年上半", "2027 年下半", "2027 年中", "2027 年第 4 季", "2027-08-22"]);
  const deal = actions.entries.find((e) => e.status === "PENDING" && /half/.test(e.expected_close));
  const eq = { sym: deal.target_symbol, name: "X", ccy: "USD", type: "EQUITY", exch: "NYSE", px: 50, date: day(1), d1: null, r6: null, r1: null, r2: null, r2s: null, listed: null, hi52: null, lo52: null, hv20: null, hv60: null, acuteBreak: null, splits: [], fin: null, edge: null };
  expect(textOf(buildLiveGlobalCompanyMessages(eq))).toContain(`預計交割 ${closeZh(deal.expected_close)}`);
});

it("the rule test on the Top20 card says when it was run", async () => {
  const top = await vmTop();
  expect(textOf(buildTop20FlexFromViewModel({ ...top, r5: { oos: [7.3, 7], on: "2026-11-29" } }))).toContain("（測試期 7 季，2026-11-29 計算）");
  expect(textOf(buildTop20FlexFromViewModel({ ...top, r5: { oos: [7.3, 7] } }))).toContain("（測試期 7 季）");
});

it("a live option card says from which day its quotes are", async () => {
  vi.useFakeTimers(); vi.setSystemTime(Date.parse("2026-12-26T09:00:00Z")); stubCaches();
  try {
    const at = (iso) => Date.parse(iso) / 1000, expiry = at("2027-01-15T00:00:00Z");
    const calls = [105, 110, 115].map((strike) => { const p = bsPriceDelta(101, strike, 20 / 365, 0.5, false, 0.04)[0]; return { strike, bid: +(p * 0.98).toFixed(2), ask: +(p * 1.02).toFixed(2), openInterest: 900, volume: 90 }; });
    const quote = { regularMarketPrice: 101, currency: "USD", regularMarketTime: at("2026-12-24T01:00:00Z") };
    const net = fakeFetch([...yahooAuth("CRUMB"), [/finance\/options\/ABC\?/, { optionChain: { result: [{ quote, expirationDates: [expiry], options: [{ expirationDate: expiry, calls, puts: [] }] }] } }]]);
    const cycle = await liveOptionCycle({ V342_GLOBAL_LIVE_ENABLED: "true" }, "ABC", "monthly", net.fn);
    expect(textOf(buildCoveredCallMessages(cycle, "每月期權"))).toContain("來源頁報價日 2026-12-23");
    const only = { ...cycle, suggestions: [], middle_suggestion: null, strategies: {}, quote_observation: { kind: "TWO_SIDED", strike: 107, bid: 2, ask: 2.1, last: null, annualized_yield: 0.3, oi: 1, volume: 1 } };
    expect(textOf(buildCoveredCallMessages(only, "每月期權"))).toContain("報價日 2026-12-23");
  } finally { vi.useRealTimers(); vi.unstubAllGlobals(); }
});

it("the option card of a symbol that stopped trading does not say: ask again after the open", async () => {
  const expiry = Date.parse("2027-01-15T00:00:00Z") / 1000, leg = (strike) => ({ strike, bid: 0, ask: 0, lastPrice: 0.3, openInterest: 100, volume: 0 });
  const answer = async (back) => {
    const quote = { regularMarketPrice: 5, currency: "USD", marketState: "PRE", regularMarketTime: NOW / 1000 - back * 86400 };
    const net = fakeFetch([...yahooAuth("CRUMB"), [/finance\/options\/ABC\?/, { optionChain: { result: [{ quote, expirationDates: [expiry], options: [{ expirationDate: expiry, calls: [leg(6)], puts: [leg(4)] }] }] } }]]);
    return textOf(await ask(await envOf({}, { V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: net.fn }), "ABC 期權"));
  };
  expect(await answer(4)).toContain("美股非盤中");
  expect(await answer(15)).toContain(`最後收盤價是 ${day(15)} 的，可能停牌、下市或改代號`);
});
