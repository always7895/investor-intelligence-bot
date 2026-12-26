// Two buy strategies with a limited loss on the monthly contract: protective put and bull call spread.
// The numbers are in config/option-ideas-v1.json; scripts/option_ideas.py applies the same steps to the sealed chains.
import rules from "../../../config/option-ideas-v1.json";
import { divider, footnote, LINE_THEME as T, BOLD, noticeBanner, railTitle, rowBox, uiBox, uiText } from "../line-messages";
import { bnkCatalog, clampNum, inRange, isFiniteNum, isRecord, positiveNum,tF} from "./shared-kit";

const RF = 0.04;
export function normCdf(x: any) {
  if (x <= -8) return 0;
  if (x >= 8) return 1;
  const b2 = Math.abs(x), sq = b2 * b2;
  let bh = b2, b3 = bh;
  for (let d = 3; bh > b3 * Number.EPSILON; d += 2) { bh *= sq / d; b3 += bh; }
  const bM = Math.exp(-sq / 2) / Math.sqrt(2 * Math.PI) * b3;
  return clampNum(x < 0 ? 0.5 - bM : 0.5 + bM, 0, 1);
}
export function bsPriceDelta(spot: any, strike: any, P: any, a2: any, put: any, r = RF) {
  if (!positiveNum(spot) || !positiveNum(strike) || !positiveNum(P) || !(a2 >= 0)) return null;
  const bi = strike * Math.exp(-r * P);
  if (a2 === 0) { const diff = put ? bi - spot : spot - bi; return [Math.max(diff, 0), diff > 0 ? 1 : diff === 0 ? 0.5 : 0]; }
  const sc = a2 * Math.sqrt(P), d1 = (Math.log(spot / strike) + r * P) / sc + sc / 2, d2 = d1 - sc;
  const ab = put ? bi * normCdf(-d2) - spot * normCdf(-d1) : spot * normCdf(d1) - bi * normCdf(d2);
  const delta = normCdf(put ? -d1 : d1);
  return isFiniteNum(ab) && isFiniteNum(delta) ? [Math.max(ab, 0), delta] : null;
}
export function impliedVol(ab: any, spot: any, strike: any, P: any, put: any, r = RF) {
  const min = bsPriceDelta(spot, strike, P, 0, put, r)?.[0], max = put ? strike * Math.exp(-r * P) : spot;
  if (min === void 0 || !(ab > min) || ab >= max) return null;
  const f = (s: any) => (bsPriceDelta(spot, strike, P, s, put, r)?.[0] ?? Infinity) - ab, q = Math.sqrt(P);
  let lo = 0, hi = 1;
  while (f(hi) < 0) { lo = hi; hi *= 2; if (hi > 64) return null; }
  let s = clampNum(Math.sqrt(2 * Math.PI / P) * ab / spot, Math.max(lo, hi / 1e6), hi);
  for (let n = 0; n < 70; n++) {
    const v = f(s); if (Math.abs(v) < 1e-9) return s;
    if (v < 0) lo = s; else hi = s;
    const d1 = (Math.log(spot / strike) + r * P) / (s * q) + s * q / 2;
    const vg = spot * q * Math.exp(-d1 * d1 / 2) / 2.5066282746310002, h = v / vg;
    const t = n < 6 && vg > 1e-12 ? s - h / (1 - h * d1 * (d1 - s * q) / (2 * s)) : NaN;
    s = t > lo && t < hi ? t : (lo + hi) / 2;
  }
  return positiveNum(hi) ? s : null;
}

/** [strike, bid, ask, limit price, delta] of one contract. */
export type IdeaLeg = [number, number, number, number, number];
type ChainLeg = { strike: number; bid: number; ask: number; delta: number };
type Tools = {
  liquid: (legs: any[]) => any[];
  sell: (leg: any) => number;
  buy: (leg: any) => number;
  sure: (leg: any, put: boolean) => boolean; // the bid and the ask must give nearly the same delta
};

const PUT = rules.protective_put;
const SPREAD = rules.bull_call_spread;
export const IDEA_NAMES = ["protective_put", "bull_call_spread"] as const;
const EPS = 1e-9;

/** Legs inside the delta band that pass the liquidity rule, or the name of the rule that stopped them. */
const usable = (legs: ChainLeg[], band: number[], put: boolean, tools: Tools): any => {
  if (!legs.length) return "quote";
  const inside = legs.filter((l) => l.delta >= band[0]! && l.delta <= band[1]! && tools.sure(l, put));
  if (!inside.length) return "delta";
  const liquid = tools.liquid(inside);
  return liquid.length ? liquid : "liquid";
};

const wire = (leg: ChainLeg, limit: number): IdeaLeg => [leg.strike, leg.bid, leg.ask, limit, leg.delta];
/** The row with the smallest key; the later numbers break ties. */
const closest = (rows: any[], key: (row: any) => [number, number, number]) => [...rows].sort((a, b) => {
  const x = key(a), y = key(b);
  return x[0] - y[0] || x[1] - y[1] || x[2] - y[2];
})[0];

export function chooseIdeas(calls: ChainLeg[], puts: ChainLeg[], spot: number, days: number, tools: Tools): Record<string, any> {
  const none = (rule: string) => ({ unavailable: rule });
  if (days < rules.min_days) return { protective_put: none("days"), bull_call_spread: none("days") };
  const sCache = new Map<string, boolean>(), mTools: Tools = {
    ...tools,
    sure: (l, put) => {
      const k = `${put ? "P" : "C"}:${l.strike}:${l.bid}:${l.ask}`;
      let v = sCache.get(k);
      if (v === undefined) sCache.set(k, v = tools.sure(l, put));
      return v;
    },
  };
  const covers = usable(puts, PUT.delta, true, mTools);
  const cheap = typeof covers === "string" ? [] : covers.filter((l: any) => mTools.buy(l) <= PUT.max_cost_of_price * spot + EPS);
  const put = closest(cheap, (l) => [Math.abs(l.delta - PUT.target), l.strike, 0]);
  const buys = usable(calls, SPREAD.buy_delta, false, mTools);
  const sells = usable(calls, SPREAD.sell_delta, false, mTools);
  const stopped = [buys, sells].find((legs) => typeof legs === "string");
  const pairs = stopped ? [] : buys.flatMap((b: any) => sells
    .filter((s: any) => {
      const cost = tools.buy(b) - tools.sell(s);
      return b.strike < s.strike && cost > 0 && cost <= SPREAD.max_cost_of_width * (s.strike - b.strike) + EPS;
    })
    .map((s: any) => [b, s]));
  const pair = closest(pairs, ([b, s]) => [
    Math.abs(b.delta - SPREAD.buy_target) + Math.abs(s.delta - SPREAD.sell_target), b.strike, s.strike]);
  return {
    protective_put: put ? { put: wire(put, tools.buy(put)) } : none(typeof covers === "string" ? covers : "cost"),
    bull_call_spread: pair
      ? { buy: wire(pair[0], tools.buy(pair[0])), sell: wire(pair[1], tools.sell(pair[1])) }
      : none(stopped ?? "cost"),
  };
}

const legOk = (leg: any, spot: number, put: boolean) => {
  if (!Array.isArray(leg) || leg.length !== 5 || !leg.every(isFiniteNum)) return false;
  const [strike, bid, ask, limit, delta] = leg as IdeaLeg;
  return strike > 0 && (put ? strike < spot : strike > spot) && bid > 0 && bid <= limit && limit <= ask && inRange(delta, 0, 1);
};

/** The two blocks of a sealed or live quote; a block that is not plausible is withheld, a missing one stays missing. */
export function readIdeas(strategies: any, spot: number, refused: string): Record<string, any> {
  const good = {
    protective_put: (b: any) => legOk(b.put, spot, true),
    bull_call_spread: (b: any) => {
      if (!legOk(b.buy, spot, false) || !legOk(b.sell, spot, false)) return false;
      const { cost, gain } = spreadNumbers(b.buy, b.sell);
      return cost > 0 && gain > 0;
    },
  };
  return Object.fromEntries(IDEA_NAMES.flatMap((name) => {
    const block = strategies?.[name];
    if (block === undefined) return [];
    const kept = isRecord(block) && (typeof block.unavailable === "string" || good[name](block));
    return [[name, kept ? block : { unavailable: refused }]];
  }));
}

const cents = (value: number) => Math.round(value * 100) / 100;

/** Own 100 shares at today's price and buy one put. All amounts are for one contract (100 shares). */
export const putNumbers = (spot: number, [strike, , , limit]: IdeaLeg) => ({
  cost: cents(limit * 100), loss: cents((spot - strike + limit) * 100), breakEven: spot + limit,
});

/** Buy the lower call and sell the higher one. The cost is the most that can be lost. */
export const spreadNumbers = ([low, , , paid]: IdeaLeg, [high, , , received]: IdeaLeg) => {
  const debit = cents(paid - received);
  return { debit, cost: cents(debit * 100), loss: cents(debit * 100), gain: cents((high - low - debit) * 100), breakEven: cents(low + debit) };
};

const IC: any = bnkCatalog.ts_ui.idea_copy;
const pct = (value: number) => `${Math.round(value * 100)}%`;
const band = (range: number[]) => range.map((v) => v.toFixed(2)).join("–");
const fmt = (s: string | undefined, vars: Record<string, string>) =>
  s ? Object.entries(vars).reduce((a, [k, v]) => a.replace(`{${k}}`, v), s) : undefined;
export const IDEA_TITLES: Record<string, string> = IC.titles;

export const cspBuffettGuard = (ctx: any): string | null => {
  if (!isRecord(ctx)) return null;
  const F = isFiniteNum, r: string[] = [], rf: string[] = Array.isArray(ctx.rf) ? ctx.rf : [], has = (p: RegExp) => rf.some((x) => p.test(x));
  if ((F(ctx.ownerFcfm) && ctx.ownerFcfm < 0) || (F(ctx.fcfm) && ctx.fcfm < 0) || has(/SBC|自由現金流|失血|FCF_BURN|SBC_MASKED/)) r.push(IC.w1);
  if ((F(ctx.ni) && ctx.ni < 0) || has(/虧損|NET_LOSS/)) r.push(IC.w2);
  if ((F(ctx.intCov) && ctx.intCov < 2 && (!F(ctx.netCash) || ctx.netCash < 0)) || (F(ctx.ndEbit) && ctx.ndEbit > 3) || has(/利息|槓桿|INTEREST_COVERAGE/)) r.push(IC.w3);
  return r.length ? tF(IC.d5_csp_warn, r.join("、")) : null;
};

/** Which rule failed, in words; null when the idea exists. */
export const ideaReason = (name: string, block: any): string | null => {
  const rule = block?.unavailable;
  if (block && rule === undefined) return null;
  const vars: Record<string, string> = name === "protective_put"
    ? { band: band(PUT.delta), pct: pct(PUT.max_cost_of_price) }
    : { buy: band(SPREAD.buy_delta), sell: band(SPREAD.sell_delta), pct: pct(SPREAD.max_cost_of_width) };
  return fmt(IC.why[name]?.[rule], vars) ?? fmt(IC.why_both[rule], { min_days: String(rules.min_days) }) ?? rule ?? IC.w0;
};

type Format = { money: (value: number) => string; quote: (leg: any, verb: string) => string; percent: (value: number) => string };

const table = (rows: [string, string, boolean?][]) => uiBox(rows.map(([label, value, strong]) => rowBox([
  uiText(label, "xs", T.subtle, { flex: 2 }),
  uiText(value, "xs", T.ink, { flex: 5, align: "end", ...(strong ? BOLD : {}) }),
])), { backgroundColor: T.soft, cornerRadius: "md", paddingAll: "md", spacing: "sm" });

/** One line per idea for the overview: name and what it costs, or why there is none. */
export const ideaOverview = (quote: any, format: Format): [string, string][] => IDEA_NAMES.map((name) => {
  const block = quote.strategies?.[name], why = ideaReason(name, block);
  if (why) return [IDEA_TITLES[name]!, `無：${why}`];
  if (block.put) return [IDEA_TITLES[name]!, tF(IC.t2,format.money(block.put[0]),format.money(putNumbers(quote.spot, block.put).cost))];
  return [IDEA_TITLES[name]!, tF(IC.t3,format.money(block.buy[0]),format.money(block.sell[0]),format.money(spreadNumbers(block.buy, block.sell).cost))];
});

/** [title, body, risk line] of every idea that exists. `notes` are shown on each card (earnings before the expiry). */
export function ideaCards(quote: any, format: Format, notes: any[]): [string, any[], string][] {
  const { spot, expiry, dte } = quote, { money, percent } = format;
  const { protective_put: cover, bull_call_spread: spread } = quote.strategies ?? {};
  const day = `${Number(expiry.slice(5, 7))}/${Number(expiry.slice(8, 10))}`;
  const until: [string, string] = ["到期", tF(IC.t4,expiry,quote.quote_basis === "delayed" ? "" : IC.w4,dte)];
  const line = ([strike, bid, ask, limit_price]: IdeaLeg, verb: string) => format.quote({ strike, bid, ask, limit_price }, verb);
  const far = (price: number) => percent(price / spot - 1);
  const T = Math.max(Math.trunc(dte), 1) / 365;
  const hv20 = positiveNum(quote.historical_volatility?.hv20) ? quote.historical_volatility.hv20 : null;
  const legIv = (leg: IdeaLeg, put: boolean) => impliedVol((leg[1] + leg[2]) / 2, spot, leg[0], T, put);
  const cards: [string, any[], string][] = [];
  if (cover?.put) {
    const n = putNumbers(spot, cover.put);
    const ivP = legIv(cover.put, true);
    const volRow: [string, string, boolean?][] = ivP ? [[
      IC.w5,
      `Put IV ${(ivP * 100).toFixed(1)}%${hv20 ? `｜IV/HV20 ${(ivP / hv20).toFixed(2)}倍（${ivP / hv20 >= 1.35 ? "偏貴" : ivP / hv20 <= 0.85 ? "偏便宜" : "合理"}）` : ""}`,
    ]] : [];
    cards.push([IC.w6, [
      noticeBanner("info", tF(IC.t7,day), IC.put_banner),
      ...notes,
      table([
        [IC.w8, tF(IC.t9,money(cover.put[0]),far(cover.put[0])), true],
        ["限價", `${money(cover.put[3])}／股`, true],
        [IC.w7, `${money(n.cost)}／口`, true],
        [IC.wc, tF(IC.td,money(n.loss)), true],
        [IC.we, IC.w9, true],
        [IC.wf, `${money(n.breakEven)}（${far(n.breakEven)}）`, true],
        ...volRow,
        until,
      ]),
      divider(), railTitle("報價"), uiText(line(cover.put, "買進"), "xs"),
      footnote(tF(IC.tg,band(PUT.delta),PUT.target,cover.put[4].toFixed(2),pct(PUT.max_cost_of_price))),
    ], IC.put_risk]);
  }
  if (spread?.buy) {
    const n = spreadNumbers(spread.buy, spread.sell);
    const ivB = legIv(spread.buy, false), ivS = legIv(spread.sell, false);
    const pop = ivB ? normCdf((Math.log(spot / n.breakEven) + (RF - 0.5 * ivB * ivB) * T) / (ivB * Math.sqrt(T))) : null;
    const rr = n.loss > 0 ? n.gain / n.loss : null;
    const extraRows: [string, string, boolean?][] = [
      ...(rr !== null ? [[IC.wh, tF(IC.tc,rr.toFixed(2),pop !== null ? tF(IC.t0,Math.round(pop * 100)) : "")] as [string, string]] : []),
      ...(ivB && ivS ? [[IC.wi, tF(IC.tj,(ivB * 100).toFixed(1),(ivS * 100).toFixed(1),((ivB - ivS) * 100 >= 0 ? "+" : "") + ((ivB - ivS) * 100).toFixed(1))] as [string, string]] : []),
    ];
    cards.push([IC.wk, [
      noticeBanner("info", tF(IC.tl,day,money(spread.sell[0])), IC.spread_banner),
      ...notes,
      table([
        [IC.wm, tF(IC.t9,money(spread.buy[0]),far(spread.buy[0])), true],
        [IC.wn, tF(IC.t9,money(spread.sell[0]),far(spread.sell[0])), true],
        [IC.wd, tF(IC.to,money(n.debit)), true],
        [IC.w7, `${money(n.cost)}／口`, true],
        [IC.wc, tF(IC.tp,money(n.loss)), true],
        [IC.we, tF(IC.tq,money(n.gain),money(spread.sell[0])), true],
        [IC.wf, `${money(n.breakEven)}（${far(n.breakEven)}）`, true],
        ...extraRows,
        until,
      ]),
      divider(), railTitle("報價"), uiText(line(spread.buy, "買進"), "xs"), uiText(line(spread.sell, "賣出"), "xs"),
      footnote(tF(IC.tr,band(SPREAD.buy_delta),band(SPREAD.sell_delta),SPREAD.buy_target.toFixed(2),SPREAD.sell_target,spread.buy[4].toFixed(2),spread.sell[4].toFixed(2),pct(SPREAD.max_cost_of_width))),
    ], IC.spread_risk]);
  }
  return cards;
}
