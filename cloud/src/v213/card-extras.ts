import {
  BOLD, LINE_THEME as T, TAP, TOKENS, bubble, chip, detailsButton, disclosureLine, flexCarousel, footBox, footnote, go,
  hdrBox, menuAction, paperBox, rankBadge, rowBox, shortAltText, signColor, uiBox, uiText,
} from "../line-messages";
import { nextEarningsText } from "./earnings-note";
import {
  bnkCatalog, formatTaipeiTimestamp, inInt, inRange, isFiniteNum, isPublicCitationUrl, isRealDay, isRecord, pctFmt,
  positiveNum, shortAmt, strRange,tF} from "./shared-kit";
const CC:any=bnkCatalog.ts_ui.card_copy;

type Rule = (value: any) => boolean;
const words = (max: number): Rule => (v) => strRange(v, max) && v.trim().length > 0 && !/[\0-\x1f\x7f]/.test(v);
const percent: Rule = (v) => isFiniteNum(v) && Math.abs(v) < 100_000;
const orNull = (rule: Rule): Rule => (v) => v === null || rule(v);
const oneOf = (...list: any[]): Rule => (v) => list.includes(v);
const month: Rule = (v) => typeof v === "string" && isRealDay(`${v}-01`);
const reason = words(40);

const isEventRow: Rule = (e) =>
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

const isQlibTrack: Rule = (q) =>
  isRecord(q) && inInt(q.n, 0, 1e6) &&
  ["ir", "mdd", "ic", "ric", "icir", "icp", "turn"].every((k) => q[k] == null || (isFiniteNum(q[k]) && Math.abs(q[k]) < 1e4));

const isTrackRecord: Rule = (t) =>
  isRecord(t) && isRealDay(t.since) && isRealDay(t.d) && Array.isArray(t.rows) && t.rows.length > 0 &&
  t.rows.length <= 6 && t.rows.every(isTrackRow) &&
  (t.p12 == null || (isRecord(t.p12) && inInt(t.p12.n, 0, 1e6) && words(12)(t.p12.status) && ["mae", "bias"].every((k) => t.p12[k] == null || percent(t.p12[k])))) &&
  (t.qlib == null || isQlibTrack(t.qlib));

const HEALTH_LABEL: Record<string, string> = { ok: "正常", soon: CC.w0, stale: CC.w1, fail: "異常" };
const isHealthRow: Rule = (r) =>
  Array.isArray(r) && (r.length === 3 || r.length === 4) && words(24)(r[0]) && Object.hasOwn(HEALTH_LABEL, r[1]) &&
  (r[2] === null || (typeof r[2] === "string" && /^\d{4}-\d\d-\d\dT\d\d:\d\dZ$/.test(r[2]) && Number.isFinite(Date.parse(r[2])))) &&
  (r.length === 3 || r[3] === "" || words(40)(r[3]));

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

const pct = (v: number) => pctFmt(v / 100, Math.abs(v) >= 100 ? 0 : 1, true);
export const checkLevel = (score: number) => (score >= 70 ? "高" : score >= 50 ? "中" : "低");
export const growthLabel = (facts: any) => facts?.yB ?? CC.w3;
export const ORDER_NOTE = CC.w2;

export function estimateLine(facts: any, price?: number | null, single = false): string {
  const p12 = facts?.p12 ?? price;
  const orders = facts?.o12 != null ? `${pct(facts.o12)}${facts.oB === "R" ? "（簽約）" : ""}`
    : facts?.oA ? shortAmt(facts.oA[0], facts.oA[1], true).replace("US$ ", "US$") : "—";
  const why = single && (p12 == null ? facts?.p12R : orders === "—" && facts?.o12R);
  return `12M 股價估 ${p12 == null ? "—" : pct(p12)}｜訂單估 ${orders}${why ? `（${why}）` : ""}`;
}

const peText = (f: any) => (f?.pe != null ? `${f.pe} 倍` : f?.peR ?? CC.w4);
const yieldText = (f: any) => (f?.dy != null ? (f.dy === 0 ? CC.w5 : `${f.dy}%`) : f?.dyR ?? CC.w4);
export const valuationText = (f: any) => (f ? tF(CC.t6,peText(f),f.dy === 0 ? CC.w6 : /查無/.test(f.dyR) ? CC.w8 : yieldText(f).replace(CC.w9, "")) : "");

export function factRows(f: any): [string, string][] {
  if (!f) return [[CC.w4, CC.w7]];
  const rows: [string, string][] = [
    [CC.wh, peText(f) + (f.pe != null && f.peP ? tF(CC.t8,f.peP) : "")],
    [CC.wk, yieldText(f) + (f.dy != null && f.dyP ? tF(CC.t9,f.dyP) : "")],
    [CC.wa, nextEarningsText([f.ed, f.es])],
  ];
  const business: [string, string | undefined][] = [
    ["產品", f.pr ?? f.prR],
    ["客戶", f.cu ?? f.cuR],
    ["擴廠", f.cx != null ? tF(CC.tm,pct(f.cx),f.cxP ? `（${f.cxP}）` : "") : f.cxR],
  ];
  const missing = business.filter(([, text]) => !text).map(([label]) => label);
  rows.push(...business.filter((r): r is [string, string] => Boolean(r[1])));
  if (missing.length) rows.push([CC.w4, missing.join("、")]);
  return rows;
}

export const TAG: Record<string, [string, string]> = {
  利多: [TOKENS.up, TOKENS.upTint], 訂單: [TOKENS.alert, TOKENS.alertTint], 利空: [TOKENS.down, TOKENS.downTint],
  ATM: [TOKENS.alert, TOKENS.alertTint], 併購: ["#2F4B6E", T.accentTint],
  中性: [TOKENS.pillText, TOKENS.pill], "13F": [TOKENS.pillText, TOKENS.pill],
};
export const tagPill = (tag: string) =>
  uiBox([uiText(tag, "xxs", T.onInk, { ...BOLD, align: "center", wrap: false })],
    { backgroundColor: TAG[tag]![0], cornerRadius: "xxl", paddingAll: "xs", width: "36px", height: "20px", flex: 0 });

const labels = (codes: string) => codes.split(" ").map((c) => (bnkCatalog.sr_sig_zh as any)[c]);
const BAD_NEWS = new Set<string>([CC.wb, CC.wc, ...labels(bnkCatalog.ts_ui.bad_news)]);
const PLAIN: Record<string, string> = bnkCatalog.ts_ui.plain_bad;

export const signals = (check: any) => ({
  good: (check?.op ?? []) as string[],
  bad: ((check?.rf ?? []) as string[]).filter((s) => BAD_NEWS.has(s)).map((s) => PLAIN[s] ?? s),
  notes: ((check?.rf ?? []) as string[]).filter((s) => !BAD_NEWS.has(s)),
});

export function signalRows(check: any): any[] {
  if (!check) return [];
  const { good, bad } = signals(check);
  const rows = ([["利多", good], ["利空", bad]] as [string, string[]][]).filter(([, list]) => list.length);
  return rows.length
    ? rows.map(([tag, list]) => rowBox([tagPill(tag), uiText(list.join("、"), "xs", T.ink, { flex: 1, gravity: "center" })],
      { spacing: "md", alignItems: "center" }))
    : [footnote(CC.wd)];
}

const TONE: Record<string, string> = { "+": "利多", "-": "利空", "0": "中性" };
const SOURCE_ZH: Record<string, string> = { TWSE: CC.wn, TPEx: CC.we, DART: CC.wo, AFM: CC.wp, TDNET: CC.wf, HKEX: CC.wg, ASX: CC.wq, NASDAQ_EU: CC.d5_nasdaq_eu };

export function withEvents(old: any[], facts: any): any[] {
  const rows: any[] = facts?.ev ?? [];
  if (!rows.length) return old;
  const days = new Set(rows.map((r) => r[0]));
  const warned = new Set(rows.filter((r) => r[1] === "-").map((r) => r[0]));
  return [
    ...old.filter((e) => !e.official && !(e.item && (e.tag === "利空" ? warned : days).has(e.date))),
    ...rows.map(([date, tone, text, source, url]) =>
      ({ date, tag: TONE[tone], text, src: tF(CC.th,SOURCE_ZH[source] ?? source,date), whole: true, ...(url ? { url } : {}) })),
  ];
}

const NOTICE_SOURCE: Record<string, string> = { TW: CC.wn, TWO: CC.we, KS: CC.wo, KQ: CC.wo, AS: CC.wp, T: CC.wf, HK: CC.wg, AX: CC.wq, ST: CC.d5_nasdaq_eu, CO: CC.d5_nasdaq_eu, HE: CC.d5_nasdaq_eu };
export function noEventText(symbol: string, facts: any): string {
  if (facts?.evN) return facts.evN;
  const suffix = /\.([A-Z]+)$/.exec(symbol)?.[1];
  if (!suffix) return CC.wi;
  const source = NOTICE_SOURCE[suffix];
  return !source ? CC.wj : facts ? tF(CC.tk,source) : tF(CC.tl,source);
}

export function wideRow(rank: number, title: string, value: string, lines: string[], command: string): any {
  const last = lines.length - 1;
  return uiBox([
    rowBox([rankBadge(rank), uiText(title, "sm", T.ink, { ...BOLD, flex: 9, gravity: "center" }),
      uiText(value, value.length > 6 ? "sm" : "md", signColor(value), { ...BOLD, align: "end", flex: 0 })]),
    ...lines.slice(0, last).map((line) => uiText(line, "xxs", T.subtle)),
    rowBox([uiText(lines[last], "xxs", T.muted, { flex: 1 }), { ...go(), flex: 0 }]),
  ], { spacing: "none", ...TAP, action: { type: "message", label: "完整報告", text: command } });
}

const months = (h: string) => Number(h.slice(0, -1));
const monthsLater = (day: string, n: number) => {
  const [y, m, d] = day.split("-").map(Number) as [number, number, number];
  const last = new Date(Date.UTC(y, m - 1 + n + 1, 0));
  return `${last.toISOString().slice(0, 8)}${String(Math.min(d, last.getUTCDate())).padStart(2, "0")}`;
};

export function trackLine(tr: any): string {
  if (!tr) return CC.wm;
  const done = tr.rows.find((r: any) => r.n > 0 && r.avg !== null);
  return done
    ? tF(CC.ty,months(done.h),pct(done.avg),done.bench === null ? "" : tF(CC.t0,pct(done.bench)),done.status,done.n)
    : tF(CC.tn,tr.since,monthsLater(tr.since, months(tr.rows[0].h)));
}

const trackDetail = (tr: any, r: any): [string, string][] => r.n > 0 && r.avg !== null
  ? [[pct(r.avg), [r.bench === null ? "" : tF(CC.to,pct(r.bench)), r.spy == null ? "" : tF(CC.tp,pct(r.spy)),
      r.win === null ? "" : tF(CC.tq,pctFmt(r.win / 100, 0)), tF(CC.tr,r.status,r.n)].filter(Boolean).join("｜")]]
  : [[CC.w14, tF(CC.ts,monthsLater(tr.since, months(r.h)),months(r.h))]];

const accuracy = (tr: any) => {
  const p = tr.p12;
  return p?.n > 0 && p.mae != null
    ? tF(CC.t16,p.mae,p.bias == null ? "" : p.bias === 0 ? CC.wl : tF(CC.tz,p.bias > 0 ? "高估" : "低估",Math.abs(p.bias)),p.status,p.n)
    : tF(CC.tt,monthsLater(tr.since, 12));
};
const qlibTrackLine = (tr: any): string | null => {
  const q = tr?.qlib;
  if (!isRecord(q)) return null;
  const parts = [
    isFiniteNum(q.ic) ? `IC ${q.ic >= 0 ? "+" : ""}${q.ic.toFixed(3)}` : "",
    isFiniteNum(q.ric) ? `RankIC ${q.ric >= 0 ? "+" : ""}${q.ric.toFixed(3)}` : "",
    isFiniteNum(q.icir) ? `ICIR ${q.icir >= 0 ? "+" : ""}${q.icir.toFixed(2)}${isFiniteNum(q.icp) ? `（勝率${Math.round(q.icp * 100)}%）` : ""}` : "",
    isFiniteNum(q.ir) ? `資訊比 IR ${q.ir.toFixed(2)}` : "",
    isFiniteNum(q.mdd) ? `最大回撤 ${q.mdd.toFixed(1)}%` : "",
    isFiniteNum(q.turn) ? `平均換手 ${Math.round(q.turn * 100)}%` : "",
  ].filter(Boolean);
  return parts.length ? `Qlib 風險評估：${parts.join("｜")}` : null;
};
const TRACK_NOTE = bnkCatalog.ts_ui.track_note;

export function trackRecordMessages(tr: any, text = false): any[] {
  if (!tr) return [{ type: "text", text: "選股成績：本輪封存未收錄這份紀錄，下一輪發布（台北 09:00／17:00／01:00）後再查。" }];
  const rows = tr.rows.map((r: any) => [tF(CC.tu,months(r.h)), ...trackDetail(tr, r)[0]!]) as [string, string, string][];
  const scope = tF(CC.tv,tr.since,tr.d), ql = qlibTrackLine(tr);
  if (text) return [{ type: "text", text: [tF(CC.tw,scope), ...rows.map((r) => r.join("｜")), tF(CC.tx,accuracy(tr)), ...(ql ? [ql] : []), TRACK_NOTE].join("\n") }];
  return flexCarousel(shortAltText(CC.wy, tr.d), [bubble(
    hdrBox([rowBox([chip(CC.wz), uiText(CC.w10, "xs", T.headerMuted, { flex: 1, gravity: "center" })]), uiText(CC.w11, "xl", T.headerText, BOLD), uiText(scope, "xs", T.headerMuted)]),
    paperBox([
      ...rows.map(([label, value, note]) => uiBox([
        rowBox([uiText(label, "sm", T.ink, { ...BOLD, flex: 3 }), uiText(value, "lg", signColor(value), { ...BOLD, align: "end", flex: 2 })]),
        footnote(note)], { spacing: "xs", backgroundColor: T.soft, cornerRadius: "md", paddingAll: "md" })),
      uiBox([uiText(CC.w12, "sm", T.ink, BOLD), uiText(accuracy(tr), "xs"), ...(ql ? [footnote(ql)] : [])], { spacing: "xs" }),
      footnote(TRACK_NOTE),
    ]),
    footBox([rowBox([detailsButton("Top20", "Top20"), menuAction(CC.w17, "選單")]), disclosureLine([CC.w18, CC.w13])]),
  )]);
}

export function healthLines(hs: any, sealedAt: any): { title: string; bad: { text: string; tone: string }[]; rest: string; notes: string[] } | null {
  if (!hs?.length) return null;
  const bad = hs.filter((r: any) => r[1] !== "ok"), good = hs.length - bad.length;
  return {
    title: tF(CC.t14,formatTaipeiTimestamp(sealedAt)),
    bad: bad.map(([source, status, last, why]: any) => ({
      tone: status,
      text: [source, HEALTH_LABEL[status], why, status === "soon" ? "" : last ? tF(CC.t15,formatTaipeiTimestamp(last).replace(CC.w1a, "")) : CC.w16].filter(Boolean).join("｜"),
    })),
    rest: bad.length ? tF(CC.t17,good) : tF(CC.t18,hs.length),
    notes: [...hs.filter((r: any) => r[1] === "ok" && r[3]).map((r: any) => `${r[0]}：${r[3]}`), CC.w19],
  };
}

const HOUR = 3_600_000, DAY = 24 * HOUR;

export function sourceNews(rows: any[], sealedAt: any, book: any, now: number): { text: string; seen: any; told: any } {
  const seen = { ...book }, told = { ...book }, lines: string[] = [], over: string[] = [];
  const time = (t: any) => formatTaipeiTimestamp(t).replace(CC.w1a, "");
  let due = false, repair = false, review = false;
  for (const [source, status, last, why = ""] of rows) for (const key of [source, `${source}+`]) {
    const [since, before] = book[key] ?? [0, 0], hourly = source === "選股計算";
    if (status !== "ok" && (status === "soon") === (key !== source)) {
      const start = since || now, ok = last ? Date.parse(last) : 0;
      const read = /停在|起沒有/.test(why) || Date.parse(sealedAt) - ok < 8 * HOUR;
      seen[key] = told[key] = [start, before];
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
    tF(CC.t1b,formatTaipeiTimestamp(now)), ...lines, over.length ? tF(CC.t1c,over.join("、")) : "",
    repair ? bnkCatalog.ts_ui.source_news_repair : "",
    review ? bnkCatalog.ts_ui.source_news_review : "",
  ].filter(Boolean).join("\n");
  return { text, seen, told };
}
