// Optional parts of the sealed Top20 body (v19.5.0) and the card pieces made from them:
//   x  = facts per symbol, written by scripts/card_extras.py
//   tr = what the published Top20 did afterwards, written by scripts/track_record.py
//   hs = health of the data sources, written by scripts/source_health.py
// Every part and every field may be missing. A bad field is deleted, never its row or the body; the card then says why.
import {
  BOLD, LINE_THEME as T, TAP, TOKENS, bubble, chip, detailsButton, disclosureLine, flexCarousel, footBox, footnote, go,
  hdrBox, menuAction, paperBox, rankBadge, rowBox, shortAltText, signColor, uiBox, uiText,
} from "../line-messages";
import { nextEarningsText } from "./earnings-note";
import {
  bnkCatalog, formatTaipeiTimestamp, inInt, inRange, isFiniteNum, isPublicCitationUrl, isRealDay, isRecord, pctFmt,
  positiveNum, shortAmt, strRange,
} from "./shared-kit";

// ---- validation ------------------------------------------------------------------------------------------

type Rule = (value: any) => boolean;
const words = (max: number): Rule => (v) => strRange(v, max) && v.trim().length > 0 && !/[\0-\x1f\x7f]/.test(v);
const percent: Rule = (v) => isFiniteNum(v) && Math.abs(v) < 100_000;
const orNull = (rule: Rule): Rule => (v) => v === null || rule(v);
const oneOf = (...list: any[]): Rule => (v) => list.includes(v);
const month: Rule = (v) => typeof v === "string" && isRealDay(`${v}-01`);
const reason = words(40);

export const isEventRow: Rule = (e) =>
  Array.isArray(e) && e.length === 5 && isRealDay(e[0]) && oneOf("+", "-", "0")(e[1]) && words(60)(e[2]) &&
  words(16)(e[3]) && (e[4] === "" || (isPublicCitationUrl(e[4]) && e[4].length <= 160));

const FIELD_RULES: Record<string, Rule> = {
  p12: orNull(percent), p12R: reason, pB: oneOf("A", "B"),
  r12: orNull(percent), r12R: reason, rB: oneOf(1, 2, 3, 4, 5, "S", "L", "P"),
  o12: orNull(percent), o12R: reason, oB: oneOf("R", "V"),
  oA: (v) => Array.isArray(v) && v.length === 2 && positiveNum(v[0]) && /^[A-Z]{3}$/.test(v[1]),
  pe: orNull((v) => positiveNum(v) && v < 100_000), peR: reason, peP: month,
  dy: orNull((v) => inRange(v, 0, 100)), dyR: reason, dyP: month,
  cx: orNull(percent), cxR: reason, cxP: reason,
  pr: words(60), prR: reason, cu: words(60), cuR: reason,
  ed: isRealDay, es: oneOf(0, 1),
  yB: words(8),
  ev: (v) => Array.isArray(v) && v.length > 0 && v.length <= 2 && v.every(isEventRow),
  evN: reason,
};

const isTrackRow: Rule = (r) =>
  isRecord(r) && /^\d{1,2}M$/.test(r.h) && inInt(r.n, 0, 1e6) && words(12)(r.status) &&
  ["avg", "bench", "win"].every((k) => orNull(percent)(r[k])) && (r.spy == null || percent(r.spy));

const isTrackRecord: Rule = (t) =>
  isRecord(t) && isRealDay(t.since) && isRealDay(t.d) && Array.isArray(t.rows) && t.rows.length > 0 &&
  t.rows.length <= 6 && t.rows.every(isTrackRow) &&
  (t.p12 == null || (isRecord(t.p12) && inInt(t.p12.n, 0, 1e6) && words(12)(t.p12.status) && ["mae", "bias"].every((k) => t.p12[k] == null || percent(t.p12[k]))));

const HEALTH_LABEL: Record<string, string> = { ok: "正常", soon: "即將到期", stale: "資料較舊", fail: "異常" };
const isHealthRow: Rule = (r) =>
  Array.isArray(r) && (r.length === 3 || r.length === 4) && words(24)(r[0]) && Object.hasOwn(HEALTH_LABEL, r[1]) &&
  (r[2] === null || (typeof r[2] === "string" && /^\d{4}-\d\d-\d\dT\d\d:\d\dZ$/.test(r[2]) && Number.isFinite(Date.parse(r[2])))) &&
  (r.length === 3 || r[3] === "" || words(40)(r[3]));

/** Called by the parser of the sealed Top20 body, on the parsed object. */
export function cleanExtras(body: any): void {
  if (isRecord(body.x)) {
    for (const [symbol, facts] of Object.entries<any>(body.x)) {
      if (!isRecord(facts)) delete body.x[symbol];
      else for (const key of Object.keys(facts)) { let ok = false; try { ok = Boolean(FIELD_RULES[key]?.(facts[key])); } catch {} if (!ok) delete facts[key]; }
    }
  } else delete body.x;
  if (!isTrackRecord(body.tr)) delete body.tr;
  const health = Array.isArray(body.hs) ? body.hs.slice(0, 20).filter(isHealthRow) : [];
  if (health.length) body.hs = health;
  else delete body.hs;
}

// ---- words for numbers -----------------------------------------------------------------------------------

/** Signed percent of a value that is already in percent. */
const pct = (v: number) => pctFmt(v / 100, Math.abs(v) >= 100 ? 0 : 1, true);

/** Scores are never shown. 50 is the entry mark of the radar (config/dynamic-pool-v1.json); the Top20 sits above 70. */
export const checkLevel = (score: number) => (score >= 70 ? "高" : score >= 50 ? "中" : "低");

/** "最新季" unless the seal says that the growth was measured in another way. */
export const growthLabel = (facts: any) => facts?.yB ?? "最新季";

export const ORDER_NOTE = "訂單估：「簽約」＝已簽約訂單年增，金額＝12 個月內可認列的訂單，其餘隨營收推估";

/** Row line of the global list. `price` replaces a missing p12 (the estimate of the SEC list); a card of one company
 *  (`single`) has room for the reason of a missing figure. */
export function estimateLine(facts: any, price?: number | null, single = false): string {
  const p12 = facts?.p12 ?? price;
  const orders = facts?.o12 != null ? `${pct(facts.o12)}${facts.oB === "R" ? "（簽約）" : ""}`
    : facts?.oA ? shortAmt(facts.oA[0], facts.oA[1], true).replace("US$ ", "US$") : "—";
  const why = single && (p12 == null ? facts?.p12R : orders === "—" && facts?.o12R);
  return `12M 股價估 ${p12 == null ? "—" : pct(p12)}｜訂單估 ${orders}${why ? `（${why}）` : ""}`;
}

const peText = (f: any) => (f?.pe != null ? `${f.pe} 倍` : f?.peR ?? "本輪未收錄");
const yieldText = (f: any) => (f?.dy != null ? `${f.dy}%` : f?.dyR ?? "本輪未收錄");
/** One line where the space is short: the large Top20 card and the sealed card of the other names. */
export const valuationText = (f: any) => (f ? `本益比 ${peText(f)}｜殖利率 ${/查無/.test(f.dyR) ? "近一年未配發" : yieldText(f).replace("股利資料", "")}` : "");

/** [label, text] rows of the company card: valuation, next report, products, customers, expansion. */
export function factRows(f: any): [string, string][] {
  if (!f) return [["本輪未收錄", "本益比、殖利率、財報日、產品、客戶、擴廠"]];
  const rows: [string, string][] = [
    ["本益比", peText(f) + (f.pe != null && f.peP ? `（近四季至 ${f.peP}）` : "")],
    ["殖利率", yieldText(f) + (f.dy != null && f.dyP ? `（近一年至 ${f.dyP}）` : "")],
    ["下次財報", nextEarningsText([f.ed, f.es])],
  ];
  const business: [string, string | undefined][] = [
    ["產品", f.pr ?? f.prR],
    ["客戶", f.cu ?? f.cuR],
    ["擴廠", f.cx != null ? `資本支出年增 ${pct(f.cx)}${f.cxP ? `（${f.cxP}）` : ""}` : f.cxR],
  ];
  const missing = business.filter(([, text]) => !text).map(([label]) => label);
  rows.push(...business.filter((r): r is [string, string] => Boolean(r[1])));
  if (missing.length) rows.push(["本輪未收錄", missing.join("、")]);
  return rows;
}

// ---- good news, bad news ---------------------------------------------------------------------------------

export const TAG: Record<string, [string, string]> = {
  利多: [TOKENS.up, TOKENS.upTint], 訂單: [TOKENS.alert, TOKENS.alertTint], 利空: [TOKENS.down, TOKENS.downTint],
  ATM: [TOKENS.alert, TOKENS.alertTint], 併購: ["#2F4B6E", T.accentTint],
  中性: [TOKENS.pillText, TOKENS.pill], "13F": [TOKENS.pillText, TOKENS.pill],
};
export const tagPill = (tag: string) =>
  uiBox([uiText(tag, "xxs", T.onInk, { ...BOLD, align: "center", wrap: false })],
    { backgroundColor: TAG[tag]![0], cornerRadius: "xxl", paddingAll: "xs", width: "36px", height: "20px", flex: 0 });

// The seal lists what the financial check confirmed (op) and what it flagged (rf). Only these flags are bad news;
// the others describe how a number was read (currency, split, half-year report) and stay a plain note.
const labels = (codes: string) => codes.split(" ").map((c) => (bnkCatalog.sr_sig_zh as any)[c]);
const BAD_NEWS = new Set<string>(["處置股分盤交易", "證交所注意股", ...labels(
  "REVENUE_STEP_CHANGE GROSS_MARGIN_CONTRACTING INVENTORY_OUTPACING_REVENUE RECEIVABLES_OUTPACING_REVENUE " +
  "CASH_CONVERSION_WEAK EQUITY_CAPTURE_OVERHANG ATM_SALES_OVERHANG AUDITOR_CHANGE_8K_401 IMPAIRMENT_8K_206 " +
  "LEAD_BULLWHIP_BLOCKED MA_INORGANIC_DISCOUNT MILESTONE_MIRAGE_CLAMP CYCLICAL_PEAK_MARGIN_HIGH CYCLICAL_PEAK_TRAP " +
  "BASE_EFFECT_2Y_STACK CAPEX_BLOAT_LOW_IROIC CASHFLOW_FLOAT_ANOMALY INTEREST_COVERAGE_DISTRESS " +
  "ONE_OFF_OPERATING_GAIN_SUSPECT NON_OPERATING_INTEREST_WINDFALL SERIAL_ATM_OVERHANG ACQUISITION_UNQUANTIFIED " +
  "SLOAN_ACCRUAL_HIGH SBC_MASKED_FCF FCF_BURN_DAMPER CYCLICAL_PEAK_INVENTORY_TRAP LOW_MARGIN_PASSTHROUGH_DRAG")]);
const PLAIN: Record<string, string> = { 單季營收跳躍變化: "營收單季暴增，能否延續待查" };

export const signals = (check: any) => ({
  good: (check?.op ?? []) as string[],
  bad: ((check?.rf ?? []) as string[]).filter((s) => BAD_NEWS.has(s)).map((s) => PLAIN[s] ?? s),
  notes: ((check?.rf ?? []) as string[]).filter((s) => !BAD_NEWS.has(s)),
});

/** 利多 and 利空 from the company's own figures; a word next to every colour. */
export function signalRows(check: any): any[] {
  if (!check) return [];
  const { good, bad } = signals(check);
  const rows = ([["利多", good], ["利空", bad]] as [string, string[]][]).filter(([, list]) => list.length);
  return rows.length
    ? rows.map(([tag, list]) => rowBox([tagPill(tag), uiText(list.join("、"), "xs", T.ink, { flex: 1, gravity: "center" })],
      { spacing: "md", alignItems: "center" }))
    : [footnote("財報數字本輪沒有利多或利空訊號")];
}

const TONE: Record<string, string> = { "+": "利多", "-": "利空", "0": "中性" };
const SOURCE_ZH: Record<string, string> = { TWSE: "證交所", TPEx: "櫃買中心", DART: "韓國 DART", AFM: "荷蘭 AFM" };

/** Events of the deep card plus the sealed `ev` rows. The latter carry the real subject, so they replace the bare labels. */
export function withEvents(old: any[], facts: any): any[] {
  const rows: any[] = facts?.ev ?? [];
  if (!rows.length) return old;
  const days = new Set(rows.map((r) => r[0]));
  const warned = new Set(rows.filter((r) => r[1] === "-").map((r) => r[0])); // a red-flag filing never disappears behind other news
  return [
    ...old.filter((e) => !e.official && !(e.item && (e.tag === "利空" ? warned : days).has(e.date))),
    ...rows.map(([date, tone, text, source, url]) =>
      ({ date, tag: TONE[tone], text, src: `來源：${SOURCE_ZH[source] ?? source} ${date}`, whole: true, ...(url ? { url } : {}) })),
  ];
}

const NOTICE_SOURCE: Record<string, string> = { TW: "證交所", TWO: "櫃買中心", KS: "韓國 DART", KQ: "韓國 DART", AS: "荷蘭 AFM" };
/** Why a company card has no event. A market without a source must not read like "nothing happened". */
export function noEventText(symbol: string, facts: any): string {
  if (facts?.evN) return facts.evN;
  const suffix = /\.([A-Z]+)$/.exec(symbol)?.[1];
  if (!suffix) return "近期無已確認事件（來源：SEC 申報，非即時新聞）";
  const source = NOTICE_SOURCE[suffix];
  return !source ? "本市場未接公告來源" : facts ? `近 30 日未收到公告（來源：${source}）` : `本輪未收錄公告（來源：${source}）`;
}

// ---- list row --------------------------------------------------------------------------------------------

/** Three-line list row: name and value, then full-width lines; the last one ends with the link word. */
export function wideRow(rank: number, title: string, value: string, lines: string[], command: string): any {
  const last = lines.length - 1;
  return uiBox([
    rowBox([rankBadge(rank), uiText(title, "sm", T.ink, { ...BOLD, flex: 9, gravity: "center" }),
      uiText(value, value.length > 6 ? "sm" : "md", signColor(value), { ...BOLD, align: "end", flex: 0 })]),
    ...lines.slice(0, last).map((line) => uiText(line, "xxs", T.subtle)),
    rowBox([uiText(lines[last], "xxs", T.muted, { flex: 1 }), { ...go(), flex: 0 }]),
  ], { spacing: "none", ...TAP, action: { type: "message", label: "完整報告", text: command } });
}

// ---- track record ----------------------------------------------------------------------------------------

const months = (h: string) => Number(h.slice(0, -1));
const monthsLater = (day: string, n: number) => {
  const [y, m, d] = day.split("-").map(Number) as [number, number, number];
  const last = new Date(Date.UTC(y, m - 1 + n + 1, 0));
  return `${last.toISOString().slice(0, 8)}${String(Math.min(d, last.getUTCDate())).padStart(2, "0")}`;
};

/** One line for the Top20 cover: the shortest horizon that has finished lists, else when the first one finishes. */
export function trackLine(tr: any): string {
  if (!tr) return "選股成績：本輪封存未收錄";
  const done = tr.rows.find((r: any) => r.n > 0 && r.avg !== null);
  return done
    ? `選股成績：入選後 ${months(done.h)} 個月平均 ${pct(done.avg)}${done.bench === null ? "" : `（全球基金 ACWI ${pct(done.bench)}）`}｜${done.status}，${done.n} 個名單日`
    : `選股成績：自 ${tr.since} 起記錄，${monthsLater(tr.since, months(tr.rows[0].h))} 起才有滿期結果`;
}

const trackDetail = (tr: any, r: any): [string, string][] => r.n > 0 && r.avg !== null
  ? [[pct(r.avg), [r.bench === null ? "" : `全球基金 ACWI ${pct(r.bench)}`, r.spy == null ? "" : `美股 SPY ${pct(r.spy)}`,
      r.win === null ? "" : `勝過全球基金的名單日 ${pctFmt(r.win / 100, 0)}`, `${r.status}，共 ${r.n} 個名單日`].filter(Boolean).join("｜")]]
  : [["觀察中", `最早的名單 ${monthsLater(tr.since, months(r.h))} 才滿 ${months(r.h)} 個月`]];

const accuracy = (tr: any) => {
  const p = tr.p12;
  return p?.n > 0 && p.mae != null
    ? `平均誤差 ${p.mae} 個百分點${p.bias == null ? "" : p.bias === 0 ? "，整體無明顯偏誤" : `，整體${p.bias > 0 ? "高估" : "低估"} ${Math.abs(p.bias)} 個百分點`}（${p.status}，${p.n} 筆）`
    : `第一批預估 ${monthsLater(tr.since, 12)} 才滿 12 個月，之前無法檢驗`;
};
const TRACK_NOTE = "算法：每個名單日的 20 檔平均，以美元計，還原分割、不含股息；停牌或下市以最後價格計算。相鄰名單多為同一批公司，少於 20 個名單日只算初步。過去表現不代表未來。";

export function trackRecordMessages(tr: any, text = false): any[] {
  if (!tr) return [{ type: "text", text: "選股成績：本輪封存未收錄這份紀錄，下一輪發布（台北 09:00／17:00／01:00）後再查。" }];
  const rows = tr.rows.map((r: any) => [`入選後 ${months(r.h)} 個月`, ...trackDetail(tr, r)[0]!]) as [string, string, string][];
  const scope = `自 ${tr.since} 起記錄，截至 ${tr.d}`;
  if (text) return [{ type: "text", text: [`【選股成績｜全球 Top20】${scope}`, ...rows.map((r) => r.join("｜")), `12M 股價估準不準：${accuracy(tr)}`, TRACK_NOTE].join("\n") }];
  return flexCarousel(shortAltText("選股成績｜全球 Top20 入選後的股價表現", tr.d), [bubble(
    hdrBox([rowBox([chip("選股成績"), uiText("全球 Top20", "xs", T.headerMuted, { flex: 1, gravity: "center" })]), uiText("入選後的實際表現", "xl", T.headerText, BOLD), uiText(scope, "xs", T.headerMuted)]),
    paperBox([
      ...rows.map(([label, value, note]) => uiBox([
        rowBox([uiText(label, "sm", T.ink, { ...BOLD, flex: 3 }), uiText(value, "lg", signColor(value), { ...BOLD, align: "end", flex: 2 })]),
        footnote(note)], { spacing: "xs", backgroundColor: T.soft, cornerRadius: "md", paddingAll: "md" })),
      uiBox([uiText("12M 股價估準不準", "sm", T.ink, BOLD), uiText(accuracy(tr), "xs")], { spacing: "xs" }),
      footnote(TRACK_NOTE),
    ]),
    footBox([rowBox([detailsButton("Top20", "Top20"), menuAction("回選單", "選單")]), disclosureLine(["日收盤", "非投資建議"])]),
  )]);
}

// ---- source health ---------------------------------------------------------------------------------------

/** Lines for the card 系統狀態: what is wrong first, then a count, then notes on rows that work. */
export function healthLines(hs: any, sealedAt: any): { title: string; bad: { text: string; tone: string }[]; rest: string; notes: string[] } | null {
  if (!hs?.length) return null;
  const bad = hs.filter((r: any) => r[1] !== "ok"), good = hs.length - bad.length;
  return {
    title: `資料來源｜截至 ${formatTaipeiTimestamp(sealedAt)}`,
    bad: bad.map(([source, status, last, why]: any) => ({
      tone: status,
      text: [source, HEALTH_LABEL[status], why, status === "soon" ? "" : last ? `上次成功 ${formatTaipeiTimestamp(last).replace("（台北）", "")}` : "沒有成功紀錄"].filter(Boolean).join("｜"),
    })),
    rest: bad.length ? `其餘 ${good} 項正常` : `${hs.length} 項資料來源全部正常`,
    notes: [...hs.filter((r: any) => r[1] === "ok" && r[3]).map((r: any) => `${r[0]}：${r[3]}`), "休市日沒有新收盤價，屬正常。"],
  };
}

// ---- what the owner has to hear --------------------------------------------------------------------------

const HOUR = 3_600_000, DAY = 24 * HOUR;

/** One message about all sources; text is "" when there is nothing to say. `book` keeps [first seen, last told] per problem:
 *  `seen` is the new book when nothing was sent, `told` when the message went out. */
export function sourceNews(rows: any[], sealedAt: any, book: any, now: number): { text: string; seen: any; told: any } {
  const seen = { ...book }, told = { ...book }, lines: string[] = [], over: string[] = [];
  const time = (t: any) => formatTaipeiTimestamp(t).replace("（台北）", "");
  let due = false, repair = false, review = false;
  for (const [source, status, last, why = ""] of rows) for (const key of [source, `${source}+`]) {
    const [since, before] = book[key] ?? [0, 0], hourly = source === "選股計算";
    if (status !== "ok" && (status === "soon") === (key !== source)) {
      const start = since || now, ok = last ? Date.parse(last) : 0;
      // the fetch works, what it brings is old: such a row says so in words, its time is that of the fetch
      const read = /停在|起沒有/.test(why) || Date.parse(sealedAt) - ok < 8 * HOUR;
      seen[key] = told[key] = [start, before];
      // a day of bad publications in a row, and two days without a success: no catch-up, no holiday, no market that is a few hours late
      if (status !== "soon" && !(now - start >= (hourly ? 9 * HOUR : DAY) && (read || now - ok >= (hourly ? DAY : 2 * DAY)))) continue;
      const ends = status === "soon" || /到期|過期|換股/.test(why);
      lines.push(`・${source}：${why || HEALTH_LABEL[status]}${ends || /起沒/.test(why) ? "" : ok && !read ? `，上次成功 ${time(last)}` : `，${time(start)} 起`}`);
      told[key] = [start, now];
      due ||= now - before >= 7 * DAY;
      if (ends) review = true; else repair = true;
    } else if (since && (status === "ok" || status === "soon")) {
      told[key] = before ? [0, before] : undefined;
      if (before < since) seen[key] = told[key]; else if (!over.includes(source)) over.push(source);
    }
  }
  const text = !due && !over.length ? "" : [
    `【資料來源提醒】${formatTaipeiTimestamp(now)}`, ...lines, over.length ? `已恢復：${over.join("、")}` : "",
    repair ? "系統每小時自動重試，但已超過一天沒有恢復。請確認主機開著、有網路、磁碟沒滿；明天查「系統狀態」仍異常，就把這則訊息交給維護程式的人或 Claude。" : "",
    review ? "到期或變更的項目要人工處理，系統不會自己更新，請交給維護程式的人或 Claude。" : "",
  ].filter(Boolean).join("\n");
  return { text, seen, told };
}
