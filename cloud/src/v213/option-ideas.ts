// Two buy strategies with a limited loss on the monthly contract: protective put and bull call spread.
// The numbers are in config/option-ideas-v1.json; scripts/option_ideas.py applies the same steps to the sealed chains.
import rules from "../../../config/option-ideas-v1.json";
import { divider, footnote, LINE_THEME as T, BOLD, noticeBanner, railTitle, rowBox, uiBox, uiText } from "../line-messages";
import { inRange, isFiniteNum, isRecord } from "./shared-kit";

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
  const covers = usable(puts, PUT.delta, true, tools);
  const cheap = typeof covers === "string" ? [] : covers.filter((l: any) => tools.buy(l) <= PUT.max_cost_of_price * spot + EPS);
  const put = closest(cheap, (l) => [Math.abs(l.delta - PUT.target), l.strike, 0]);
  const buys = usable(calls, SPREAD.buy_delta, false, tools);
  const sells = usable(calls, SPREAD.sell_delta, false, tools);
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

const pct = (value: number) => `${Math.round(value * 100)}%`;
const band = (range: number[]) => range.map((v) => v.toFixed(2)).join("–");
const WHY: Record<string, Record<string, string>> = {
  protective_put: {
    delta: `沒有 Delta ${band(PUT.delta)} 的價外賣權`,
    cost: `合格賣權的成本都超過股價的 ${pct(PUT.max_cost_of_price)}`,
  },
  bull_call_spread: {
    delta: `缺 Delta ${band(SPREAD.buy_delta)} 的買進腿或 ${band(SPREAD.sell_delta)} 的賣出腿`,
    cost: `淨成本都超過兩履約價差距的 ${pct(SPREAD.max_cost_of_width)}`,
  },
};
const WHY_BOTH: Record<string, string> = {
  days: `離到期不到 ${rules.min_days} 天，買方時間價值流失太快`,
  quote: "沒有可用的買賣雙邊報價",
  liquid: "Delta 合格的合約價差過寬或未平倉太少",
};
export const IDEA_TITLES: Record<string, string> = { protective_put: "保護性賣權", bull_call_spread: "買權多頭價差" };

/** Which rule failed, in words; null when the idea exists. */
export const ideaReason = (name: string, block: any): string | null => {
  const rule = block?.unavailable;
  return block && rule === undefined ? null : (WHY[name]![rule] ?? WHY_BOTH[rule] ?? rule ?? "封存資料未提供此策略的篩選結果");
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
  if (block.put) return [IDEA_TITLES[name]!, `買 Put ${format.money(block.put[0])}｜一口 ${format.money(putNumbers(quote.spot, block.put).cost)}`];
  return [IDEA_TITLES[name]!, `${format.money(block.buy[0])}／${format.money(block.sell[0])}｜一口 ${format.money(spreadNumbers(block.buy, block.sell).cost)}`];
});

/** [title, body, risk line] of every idea that exists. `notes` are shown on each card (earnings before the expiry). */
export function ideaCards(quote: any, format: Format, notes: any[]): [string, any[], string][] {
  const { spot, expiry, dte } = quote, { money, percent } = format;
  const { protective_put: cover, bull_call_spread: spread } = quote.strategies ?? {};
  const day = `${Number(expiry.slice(5, 7))}/${Number(expiry.slice(8, 10))}`;
  const until: [string, string] = ["到期", `${expiry}（${quote.quote_basis === "delayed" ? "" : "擷取時 "}${dte} 天）`];
  const line = ([strike, bid, ask, limit_price]: IdeaLeg, verb: string) => format.quote({ strike, bid, ask, limit_price }, verb);
  const far = (price: number) => percent(price / spot - 1);
  const cards: [string, any[], string][] = [];
  if (cover?.put) {
    const n = putNumbers(spot, cover.put);
    cards.push(["買 Put｜保護性賣權", [
      noticeBanner("info", `適合：有 100 股，怕 ${day} 前大跌`, "付保險費續抱，到期跌破履約價的部分不再虧"),
      ...notes,
      table([
        ["買進賣權", `履約價 ${money(cover.put[0])}（${far(cover.put[0])}）`, true],
        ["限價", `${money(cover.put[3])}／股`, true],
        ["總成本", `${money(n.cost)}／口`, true],
        ["最大損失", `${money(n.loss)}（含成本）`, true],
        ["最大獲利", "無上限", true],
        ["損益兩平", `${money(n.breakEven)}（${far(n.breakEven)}）`, true],
        until,
      ]),
      divider(), railTitle("報價"), uiText(line(cover.put, "買進"), "xs"),
      footnote(`挑選：Delta ${band(PUT.delta)} 中最接近 ${PUT.target}（本檔 ${cover.put[4].toFixed(2)}），成本不超過股價 ${pct(PUT.max_cost_of_price)}；最大損失以現價持股計；流動性與限價規則同其他策略`),
    ], "到期沒跌破履約價，成本全數損失"]);
  }
  if (spread?.buy) {
    const n = spreadNumbers(spread.buy, spread.sell);
    cards.push(["買 Call｜多頭價差", [
      noticeBanner("info", `適合：看好 ${day} 前漲到 ${money(spread.sell[0])} 附近，只願賠掉成本`, "買低履約價買權、賣高履約價買權，成本較低但獲利封頂"),
      ...notes,
      table([
        ["買進買權", `履約價 ${money(spread.buy[0])}（${far(spread.buy[0])}）`, true],
        ["賣出買權", `履約價 ${money(spread.sell[0])}（${far(spread.sell[0])}）`, true],
        ["淨限價", `${money(n.debit)}／股（兩腿一起下單）`, true],
        ["總成本", `${money(n.cost)}／口`, true],
        ["最大損失", `${money(n.loss)}（就是成本）`, true],
        ["最大獲利", `${money(n.gain)}（到期漲過 ${money(spread.sell[0])}）`, true],
        ["損益兩平", `${money(n.breakEven)}（${far(n.breakEven)}）`, true],
        until,
      ]),
      divider(), railTitle("報價"), uiText(line(spread.buy, "買進"), "xs"), uiText(line(spread.sell, "賣出"), "xs"),
      footnote(`挑選：買進 Delta ${band(SPREAD.buy_delta)}、賣出 Delta ${band(SPREAD.sell_delta)}，最接近 ${SPREAD.buy_target.toFixed(2)}／${SPREAD.sell_target}（本組 ${spread.buy[4].toFixed(2)}／${spread.sell[4].toFixed(2)}）；淨成本不超過履約價差 ${pct(SPREAD.max_cost_of_width)}`),
    ], "到期沒漲過買進履約價，成本全數損失；賣出腿可能提前被指派"]);
  }
  return cards;
}
