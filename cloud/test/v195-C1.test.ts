// @ts-nocheck
import { describe, expect, it } from "vitest";
import { assertLineMessages } from "../src/line-messages";
import { cleanExtras, checkLevel, estimateLine, factRows, healthLines, noEventText, signals, trackLine, trackRecordMessages, withEvents } from "../src/v213/card-extras";
import { parseQuery } from "../src/v213/shared-kit";
import { v342QueryKind } from "../src/v213/v342-sec-growth";
import { buildCompanyUxMessages, buildTop20UxBubbles, buildTop20UxMessages, parseV345Top20ViewModel, sealedGlobalCard } from "../src/v213/v352-ux";
import * as h from "./test-harness";

const TOP20_KEY = "v213:vm:top20:v1"; // the clock of the harness is 2026-11-22
const kind = (text) => v342QueryKind(parseQuery(text));
const usCard = (ticker, extra = {}) => ({
  ticker, state: "SEC_10K_TWO_YEAR_BOUND", price_state: "NO_QUOTE", has_option_card: false, option_shard: null, name_zh: null,
  rank: null, score: 78, original_layer: "memory", annual_revenue_usd: 6e9, prior_annual_revenue_usd: 5e9, revenue_yoy: 0.2,
  net_income_margin: 0.1, filed: "2026-11-01", period_end: "2026-10-01", ...extra,
});
const NEWS = ["2026-11-20", "+", "取得客戶三年期供應合約", "TWSE", "https://mops.twse.com.tw/mops/#/web/t146sb05?companyId=2059"];
const facts = (extra = {}) => ({
  p12: 87.5, pB: "B", r12: 40, rB: 2, o12: 35.1, oB: "R", oA: [54200000000, "USD"], pe: 6.9, peP: "2026-09", dy: 0.8, dyP: "2026-09",
  cx: 45.1, cxP: "近四季至 2026-09", pr: "資料中心 76%、行動 14%（10-K FY2026）", cu: "最大客戶占營收 17%（10-K FY2026）", ed: "2027-01-28", es: 1,
  ev: [NEWS], ...extra,
});
// five markets on top of the global list; 28.6 and 61.5 are the scores that must never reach a card
const GLOBAL = [["MU", "US"], ["000660.KS", "KR"], ["6857.T", "JP"], ["2059.TW", "TW"], ["BESI.AS", "EU"]];
const ROWS = Array.from({ length: 20 }, (_, i) => [i + 1, GLOBAL[i]?.[0] ?? `ZZ${String.fromCharCode(65 + i)}`, GLOBAL[i]?.[1] ?? "US", 0.5, "BOTTLENECK_THESIS", "NONE", null, "AI"]);
const EXTRAS = {
  gt20: { v: 1, asof: "2026-11-20", cov: [39191, 8019, 25396, 341, 516], mkts: { US: 16, KR: 1, JP: 1, TW: 1, EU: 1 }, rows: ROWS },
  rdr: { v: 1, asof: "2026-11-20", rows: [[1, "DCTH", "US", 95.1, 0.7, 61.5, "F", "AI"]] },
  bnk: { v: 1, asof: "2026-11-20", items: { "2330.TW": ["P", null, 61.5, 0.5, 0.65, "AI"], NVDA: ["P", null, 28.6, 1.0, 0.7, "AI"] } },
};
const model = async (extra = {}) => {
  const body = { ...(await h.vmTop()), ...structuredClone(EXTRAS), ...structuredClone(extra) };
  return parseV345Top20ViewModel(body, body.report_sha256, h.NOW);
};
const bigCards = Object.fromEntries(GLOBAL.map(([s]) => [s, usCard(s)]));
const world = async (extra = {}) => {
  const objects = await h.viewModels();
  Object.assign(objects[TOP20_KEY], structuredClone(EXTRAS), structuredClone(extra));
  return h.envOf(objects);
};

describe("sealed extras are checked field by field", () => {
  const JUNK = [undefined, null, "", "x".repeat(200), NaN, Infinity, -1e9, {}, [], [[]], true, "2026-13-01", "a\u0000b", ["2026-11-20", "?", "t", "s", ""], [["2026-11-20", "+", "t", "s", "http://plain.example/a"]]];

  it("random damage never costs a row, a card or a LINE limit", async () => {
    const random = h.rng(1951), pick = (list) => list[Math.floor(random() * list.length)];
    const keys = Object.keys(facts());
    for (let round = 0; round < 120; round++) {
      const x = Object.fromEntries(GLOBAL.map(([s]) => [s, facts()]));
      const damaged = facts();
      for (let n = 0; n < 3; n++) damaged[pick(keys)] = pick(JUNK);
      x.MU = random() < 0.1 ? pick(JUNK) : damaged;
      const vm = await model({ x: random() < 0.05 ? pick(JUNK) : x, tr: pick(JUNK), hs: pick(JUNK) });
      expect(vm.gt20.rows).toHaveLength(20);
      expect(vm.tr).toBeUndefined();
      expect(vm.hs).toBeUndefined();
      const messages = [...buildTop20UxMessages(vm, { cards: bigCards }), ...buildCompanyUxMessages(usCard("MU"), h.GENERATED, h.GENERATED, { vm })];
      assertLineMessages(messages.slice(0, 5));
      expect(h.textOf(messages)).not.toMatch(/undefined|NaN|\[object|Infinity/);
    }
  });

  it("a bad field goes, its neighbours stay", async () => {
    const vm = await model({ x: { MU: facts({ pe: -3, cu: 5, ev: [[...NEWS.slice(0, 4), "javascript:alert(1)"]] }), AMAT: "x" } });
    const { pe, cu, ev, ...rest } = facts();
    expect(vm.x).toEqual({ MU: rest });
  });

  it("keeps the valid rows of the source health list", () => {
    const body = { hs: [["SEC 申報", "ok", "2026-11-22T00:12Z"], ["壞", "maybe", null], ["台股月營收", "fail", null, "HTTP 403"], ["選股計算", "ok", "2026-11-22T00:12Z", ""], "x"] };
    cleanExtras(body);
    expect(body.hs.map((r) => r[0])).toEqual(["SEC 申報", "台股月營收", "選股計算"]);
  });
});

describe("Top20 answers with the global list", () => {
  it("every row shows both 12-month estimates and the large cards are the first five of that list", async () => {
    const vm = await model({ x: { MU: facts(), "000660.KS": facts({ o12: 134, oB: "V", yB: "年度累計" }), "6857.T": facts({ o12: null }), "2059.TW": facts({ p12: null, o12: null, oA: undefined }) } });
    const bubbles = buildTop20UxBubbles(vm, { cards: bigCards });
    const lists = h.textOf(bubbles.slice(1, 3));
    expect(lists.match(/12M 股價估 .+?｜訂單估 ./g)).toHaveLength(20);
    for (const part of ["12M 股價估 +87.5%｜訂單估 +35.1%（簽約）", "12M 股價估 +87.5%｜訂單估 +134%", "12M 股價估 +87.5%｜訂單估 US$54.2B", "12M 股價估 —｜訂單估 —", "年度累計年增"]) expect(lists).toContain(part);
    const large = bubbles.slice(3, 8).map((b) => h.textOf(b.header));
    GLOBAL.forEach(([symbol], i) => { expect(large[i]).toContain(symbol); expect(large[i]).toContain(`#${i + 1}`); });
    expect(h.textOf(bubbles)).not.toContain("SEC 財報成長榜 #");
  });

  it("the SEC list has its own command, reachable from the Top20 card and the menu", async () => {
    for (const text of ["SEC Top20", "sec top 20", "SEC 成長 Top20", "SEC 財報成長榜", "SEC榜"]) expect(kind(text)).toEqual({ kind: "sec-top20", text: false });
    expect(kind("Top20")).toEqual({ kind: "top20", text: false });
    const env = await world();
    const sec = await h.ask(env, "SEC Top20");
    expect(h.textOf(sec)).toMatch(/SEC 財報成長榜 #1–#10[\s\S]*SEC 財報成長榜 #11–#20/);
    for (const page of ["Top20", "選單", "說明"]) expect(JSON.stringify(await h.ask(env, page))).toContain("SEC Top20");
    const text = h.textOf(await h.ask(env, "Top20 文字"));
    expect(text).toContain("12M 股價估");
    expect(text).not.toContain("【SEC 財報成長榜");
    expect(h.textOf(await h.ask(env, "SEC Top20 文字"))).toContain("【SEC 財報成長榜");
  });

  it("without a global list it says so and shows the SEC list", async () => {
    const vm = await model({ gt20: undefined });
    const text = h.textOf(buildTop20UxBubbles(vm, {}));
    expect(text).toContain("全球 Top20 本輪未收錄");
    expect(text).toContain("SEC 財報成長榜 #1–#10");
  });
});

describe("no score reaches a card", () => {
  it("radar, topics, sealed cards and the evicted note use words", async () => {
    const env = await world({ x: { "2330.TW": facts({ ev: undefined }) } });
    for (const text of ["Top20", "Top20 文字", "SEC Top20", "小型股", "小型股 文字", "瓶頸 dynamic", "瓶頸 dynamic 文字", "瓶頸 HBM 文字", "2330.TW", "NVDA", "ZZEV"]) {
      expect(h.textOf(await h.ask(env, text)), text).not.toMatch(/28\.6|61\.5|v5|指標值 \d|\d ?\/ ?100/);
    }
    expect(h.textOf(await h.ask(env, "2330.TW"))).toMatch(/Serenity 檢核"[^}]*},{[^}]*"text":"中"/);
  });

  it("the word follows the score", () => {
    expect([0, 49.9, 50, 69.9, 70, 100].map(checkLevel)).toEqual(["低", "低", "中", "中", "高", "高"]);
  });
});

describe("good and bad news", () => {
  const check = { ar: "HARDWARE_SUPPLY_BOTTLENECK", th: "BOTTLENECK_THESIS", ec: "NONE", op: ["毛利率擴張"], rf: ["庫存增速高於營收", "股票分割股數已還原", "看不懂的新標籤"] };

  it("figures become 利多 and 利空; a note about reading a number is neither", async () => {
    expect(signals(check)).toEqual({ good: ["毛利率擴張"], bad: ["庫存增速高於營收"], notes: ["股票分割股數已還原", "看不懂的新標籤"] });
    const messages = buildCompanyUxMessages(usCard("MU", { sr: check }), h.GENERATED, h.GENERATED, { vm: await model() });
    expect(h.textOf(messages)).not.toMatch(/營運訊號|風控警訊|100x/);
    expect(h.textOf(messages)).toContain("數字註記：股票分割股數已還原、看不懂的新標籤");
    // a pill holds the word itself, so the colour is never alone
    const pills = h.nodes(messages).filter((n) => n.type === "box" && ["#B42318", "#146C43"].includes(n.backgroundColor) && n.width === "36px");
    expect(pills.map((p) => [p.backgroundColor, p.contents[0].text])).toEqual([["#B42318", "利多"], ["#146C43", "利空"]]);
  });

  it("the tone of an event line comes from the seal, with source, date and link", async () => {
    const vm = await model({ x: { "2059.TW": facts({ ev: [NEWS, ["2026-11-10", "-", "董事會決議辦理私募", "TWSE", ""]] }), MU: facts({ ev: [["2026-11-20", "0", "Micron Reports Record Results", "GlobeNewswire", "https://www.globenewswire.com/a"]] }) } });
    const tw = buildCompanyUxMessages(usCard("2059.TW", { dc: { ev: [["2026-11-20", "利多：取得客戶三年期供應合約", null, 0]] } }), h.GENERATED, h.GENERATED, { vm });
    expect(h.textOf(tw).match(/取得客戶三年期供應合約/g)).toHaveLength(1);
    const tiles = h.nodes(tw).filter((n) => n.type === "box" && ["#FBEFED", "#EAF4EF"].includes(n.backgroundColor) && n.contents[0].width);
    expect(tiles.map((t) => [t.contents[0].contents[0].text, t.contents[1].contents[0].text])).toEqual([["利多", "取得客戶三年期供應合約"], ["利空", "董事會決議辦理私募"]]);
    for (const part of ["利多", "來源：證交所 2026-11-20｜看原文 ›", "利空", "來源：證交所 2026-11-10"]) expect(h.textOf(tw)).toContain(part);
    // a shelf registration of the next day does not hide the headline
    const shelf = { atm: { sh: ["S-3ASR", "2026-11-21", `1/${"1".padStart(18, "0")}/a.htm`, null] } };
    const us = h.textOf(buildTop20UxBubbles(vm, { cards: { ...bigCards, MU: usCard("MU", { dc: shelf }) } })[3]);
    expect(us).toContain("Micron Reports Record Results");
    expect(us).toContain("來源：GlobeNewswire 2026-11-20｜看原文 ›");
    expect(JSON.stringify(buildTop20UxBubbles(vm, { cards: bigCards })[3])).toContain('"uri":"https://www.globenewswire.com/a"');
  });

  it("a red-flag filing stays next to a neutral headline of the same day", () => {
    const filing = (tag, item) => ({ date: "2026-11-20", tag, item, text: item, src: "SEC" });
    const old = [filing("利空", "4.02"), filing("中性", "2.02"), { date: "2026-11-01", tag: "中性", text: "公告", official: true, src: "x" }];
    expect(withEvents(old, { ev: [["2026-11-20", "0", "news", "CNBC", ""]] }).map((e) => e.text)).toEqual(["4.02", "news"]);
    expect(withEvents(old, { ev: [["2026-11-20", "-", "財報不可依賴（8-K）", "SEC", ""]] }).map((e) => e.text)).toEqual(["財報不可依賴（8-K）"]);
    expect(withEvents(old, undefined)).toBe(old);
  });

  it("an empty event list says why, by market", () => {
    expect(noEventText("SOI.PA", {})).toBe("本市場未接公告來源");
    expect(noEventText("SOI.PA", undefined)).toBe("本市場未接公告來源");
    expect(noEventText("6857.T", {})).toBe("近 30 日未收到公告（來源：日本東證 TDnet）");
    expect(noEventText("6857.T", undefined)).toBe("本輪未收錄公告（來源：日本東證 TDnet）");
    expect(noEventText("BRK.B", {})).toBe("本市場未接公告來源");
    expect(noEventText("MU", {})).toContain("SEC 申報");
    expect(noEventText("2059.TW", {})).toBe("近 30 日未收到公告（來源：證交所）");
    expect(noEventText("2059.TW", undefined)).toBe("本輪未收錄公告（來源：證交所）");
    expect(noEventText("000660.KS", { evN: "尚未查詢本公司公告" })).toBe("尚未查詢本公司公告");
  });
});

describe("valuation, next report, products", () => {
  it("shows value and period, and the reason of a missing value", () => {
    expect(factRows(facts({ ed: "2099-01-28" }))).toEqual([
      ["本益比", "6.9 倍（近四季至 2026-09）"], ["殖利率", "0.8%（近一年至 2026-09）"], ["下次財報", "2099-01-28（預估，可能變動）"],
      ["產品", "資料中心 76%、行動 14%（10-K FY2026）"], ["客戶", "最大客戶占營收 17%（10-K FY2026）"], ["擴廠", "資本支出年增 +45.1%（近四季至 2026-09）"],
    ]);
    expect(factRows({ pe: null, peR: "近四季虧損", dy: null, dyR: "近一年財報查無股利支出", prR: "來源未提供" })).toEqual([
      ["本益比", "近四季虧損"], ["殖利率", "近一年財報查無股利支出"], ["下次財報", "財報日未知"], ["產品", "來源未提供"], ["本輪未收錄", "客戶、擴廠"],
    ]);
    expect(factRows(undefined)).toEqual([["本輪未收錄", "本益比、殖利率、財報日、產品、客戶、擴廠"]]);
  });

  it("a report date in the past is not shown", () => expect(factRows(facts({ ed: "2020-01-28" }))[2][1]).toBe("財報日未知"));

  it("a card of one company names the reason of a missing estimate", async () => {
    const row = { p12: 88, o12: null, o12R: "去年同期無訂單數可比" };
    expect(estimateLine(row)).toBe("12M 股價估 +88.0%｜訂單估 —");
    const vm = await model({ x: { NVDA: row } });
    expect(h.textOf(sealedGlobalCard("NVDA", { yoy: 1 }, vm))).toContain("訂單估 —（去年同期無訂單數可比）");
  });
});

describe("track record", () => {
  const row = (horizon, extra = {}) => ({ h: horizon, n: 0, avg: null, bench: null, win: null, status: "觀察中", ...extra });
  const record = (extra = {}) => ({ since: "2026-08-31", d: "2026-11-21", rows: ["1M", "3M", "6M", "12M"].map((m) => row(m)), p12: { n: 0, mae: null, bias: null, status: "觀察中" }, ...extra });

  it("before the first list is old enough it names the day, also at a month end", () => {
    expect(trackLine(record())).toBe("選股成績：自 2026-08-31 起記錄，2026-09-30 起才有滿期結果");
    const text = h.textOf(trackRecordMessages(record()));
    for (const part of ["最早的名單 2026-09-30 才滿 1 個月", "2027-02-28 才滿 6 個月", "第一批預估 2027-08-31 才滿 12 個月"]) expect(text).toContain(part);
  });

  it("with results it shows both sides, the sample and the sealed status", () => {
    const tr = record({ rows: [row("1M", { n: 3, avg: -1.2, bench: 0.4, spy: 0.9, win: 33.3 }), row("3M")], p12: { n: 40, mae: 41.2, bias: -8, status: "觀察中" } });
    expect(trackLine(tr)).toBe("選股成績：入選後 1 個月平均 -1.2%（全球基金 ACWI +0.4%）｜觀察中，3 個名單日");
    for (const text of [false, true]) {
      const messages = trackRecordMessages(tr, text);
      assertLineMessages(messages);
      for (const part of ["-1.2%", "ACWI +0.4%", "SPY +0.9%", "33%", "觀察中，共 3 個名單日", "平均誤差 41.2 個百分點，整體低估 8 個百分點", "不含股息", "過去表現不代表未來"]) expect(h.textOf(messages)).toContain(part);
    }
  });

  it("one broken number removes the whole record, because the parts belong together", () => {
    const keeps = (tr) => { const body = { tr }; cleanExtras(body); return Boolean(body.tr); };
    expect(keeps(record())).toBe(true);
    for (const bad of [row("1Y"), row("1M", { n: -1 }), row("1M", { avg: "1" }), row("1M", { win: undefined }), row("1M", { spy: "x" })]) expect(keeps(record({ rows: [bad] }))).toBe(false);
    expect(keeps(record({ since: null }))).toBe(false);
    expect(keeps(record({ p12: { n: 1, mae: "x", status: "觀察中" } }))).toBe(false);
  });

  it("answers the command from the seal, and says when the seal has none", async () => {
    for (const text of ["選股成績", "选股成绩", "選股績效 文字"]) expect(kind(text).kind).toBe("track-record");
    expect(h.textOf(await h.ask(await world({ tr: record() }), "選股成績"))).toContain("入選後 12 個月");
    expect(h.textOf(await h.ask(await world(), "選股成績"))).toContain("本輪封存未收錄");
    expect(h.textOf(await h.ask(await world({ tr: record() }), "Top20"))).toContain("2026-09-30 起才有滿期結果");
  });
});

describe("source health in 系統狀態", () => {
  const hs = [["SEC 申報", "ok", "2026-11-22T00:12Z"], ["台股月營收", "fail", "2026-11-21T09:00Z", "HTTP 403"], ["期權", "stale", null, "停在 11-18"], ["匯率", "soon", "2026-11-22T00:12Z", "使用權將於 2026-12-01 到期"], ["選股計算", "ok", "2026-11-22T00:12Z", "最近失敗 2 次（逾時），沿用上一版"]];

  it("problems first, then a count, then the notes", () => {
    const lines = healthLines(hs, "2026-11-22T01:00:00Z");
    expect(lines.title).toBe("資料來源｜截至 11-22 09:00（台北）");
    expect(lines.bad.map((b) => b.text)).toEqual(["台股月營收｜異常｜HTTP 403｜上次成功 11-21 17:00", "期權｜資料較舊｜停在 11-18｜沒有成功紀錄", "匯率｜即將到期｜使用權將於 2026-12-01 到期"]);
    expect(lines.rest).toBe("其餘 2 項正常");
    expect(lines.notes[0]).toBe("選股計算：最近失敗 2 次（逾時），沿用上一版");
    expect(healthLines(hs.slice(0, 1), "2026-11-22T01:00:00Z").rest).toBe("1 項資料來源全部正常");
  });

  it("the card and its text version show it; without the list the block is left out", async () => {
    for (const text of ["系統狀態", "系統狀態 文字"]) {
      expect(h.textOf(await h.ask(await world({ hs }), text))).toContain("其餘 2 項正常");
      expect(h.textOf(await h.ask(await world(), text))).not.toContain("項正常");
    }
  });
});
