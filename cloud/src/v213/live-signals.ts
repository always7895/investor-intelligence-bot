// Plain reading of the live quick screen: grades instead of points, 利多／利空 lines, and the return of a young listing.
import { bnkCatalog, isFiniteNum,tF} from "./shared-kit";
import { BOLD, LINE_THEME as T, footnote, rowBox, uiBox, uiText } from "../line-messages";
const SC:any=bnkCatalog.ts_ui.sig_copy;

/** Wording of the sealed company card for the same facts; live_forensic_zh adds the ones only the live card has. */
export const SCREEN_LABEL_ZH: Record<string, string> = bnkCatalog.sr_sig_zh;

/** Same marks as the sealed cards: 70 and 50 of 100. */
export const grade = (share: number) => (share >= 0.7 ? "高" : share >= 0.5 ? "中" : "低");

export const dilutionCheck = (pillar: number | null, flags: string[]) =>
  flags.includes("DILUTION_VETO") ? SC.w0
    : pillar === null ? SC.w1
      : flags.includes("DILUTION_WARN") ? SC.w2 : SC.w3;

const GOOD = ["TWO_Q_CONFIRMED", "BUYBACK_TAILWIND"];
const BAD = ["DILUTION_VETO", "DILUTION_WARN", "ACUTE_DRAWDOWN_THESIS_BREAK", "SBC_MASKED_FCF", "SLOAN_ACCRUAL_HIGH",
  "RECEIVABLES_OUTPACING_REVENUE", "INVENTORY_OUTPACING_REVENUE", "MA_INORGANIC_DISCOUNT", "INTEREST_COVERAGE_DISTRESS",
  "FCF_BURN_DAMPER", "NON_OPERATING_INTEREST_WINDFALL", "CASHFLOW_FLOAT_ANOMALY", "UNSPONSORED_SECONDARY_LISTING"];

export function liveSignals(fin: any, metrics: any, flags: string[], isBank?: boolean) {
  const F = isFiniteNum, bank = isBank ?? fin?.omBasis === "PTX", gmBad = flags.includes("SYNTHETIC_GM_VOIDED");
  const dEf = F(fin?.debt) ? fin.debt : F(fin?.debtEff) ? fin.debtEff : null;
  const nc = F(fin?.cash) && dEf !== null ? fin.cash - dEf : null;
  const ev = F(fin?.mcap) && dEf !== null ? fin.mcap + dEf - (fin?.cash ?? 0) : null;
  const evGp = ev !== null && ev > 0 && fin?.revTtm > 0 && fin?.gm > 0 ? ev / (fin.revTtm * fin.gm) : null;
  const facts: [string, boolean][] = [
    ["REVENUE_GROWTH", fin?.revYoy >= 0.2 && !flags.includes("TWO_Q_CONFIRMED")],
    ["OPERATING_LEVERAGE_CONFIRMED", !bank && fin?.revYoy >= 0.2 && metrics?.opMargin > 0 && (metrics.marginDelta >= 0.01 || (F(metrics.marginDelta) && metrics.opMargin - metrics.marginDelta <= 0))],
    ["GROSS_MARGIN_EXPANDING", !gmBad && fin?.gmc >= 0.02],
    ["FCF_POSITIVE_CONFIRMED", !bank && fin?.fcfm > 0 && !flags.includes("SBC_MASKED_FCF")],
    ["PREPAYMENT_RPO_CONFIRMED", fin?.clr >= 0.05 && fin?.clYoy >= 0.2],
    ["ORDER_PREPAY_LEADING", fin?.clr >= 0.02 && fin?.clYoy >= 0.2 && F(fin?.revYoy) && fin.clYoy - fin.revYoy >= 0.1],
    ["HIGH_ROIC_MOAT", !bank && ((F(fin?.roic) && fin.roic >= 0.2) || Boolean(fin?.roicHigh))],
    ["NET_CASH_FORTRESS", !bank && nc !== null && nc > 0 && fin?.revTtm > 0 && nc >= 0.1 * fin.revTtm],
    ["OWNER_FCF_STRONG", !bank && F(fin?.ownerFcfm) && fin.ownerFcfm >= 0.15],
  ];
  const troubles: [string, boolean][] = [
    ["REVENUE_DECLINE", F(fin?.revYoy) && fin.revYoy <= -0.005],
    ["NET_LOSS", (fin?.ni ?? fin?.nm ?? 0) < 0],
    ["GROSS_MARGIN_CONTRACTING", !gmBad && F(fin?.gmc) && fin.gmc <= -0.03],
    ["NEGATIVE_FCF", !bank && (fin?.fcfm ?? fin?.fcfAmt ?? 0) < 0],
    ["VALUATION_OVERHEATED", !bank && evGp !== null && evGp >= 25 && (fin?.revYoy ?? 0) < 0.5],
  ];
  const on = (rows: [string, boolean][]) => rows.filter(([, yes]) => yes).map(([code]) => code);
  return {
    good: [...flags.filter((code) => GOOD.includes(code)), ...on(facts)],
    bad: [...on(troubles), ...BAD.filter((code) => flags.includes(code))],
    notes: flags.filter((code) => !GOOD.includes(code) && !BAD.includes(code)),
  };
}

const pill = (label: string, color: string) =>
  uiBox([uiText(label, "xxs", T.onInk, { ...BOLD, align: "center" })],
    { backgroundColor: color, cornerRadius: "xxl", paddingAll: "xs", width: "36px", height: "20px", flex: 0 });

/** Same rows as on the sealed company card; none when there is no statement to read. */
export function signalLines(signals: { good: string[]; bad: string[] } | null | undefined): any[] {
  if (!signals) return [];
  const rows = ([["利多", T.up, signals.good], ["利空", T.down, signals.bad]] as const).filter(([, , list]) => list.length);
  return rows.length
    ? rows.map(([label, color, list]) => rowBox([pill(label, color), uiText(list.join("、"), "xs", T.ink, { flex: 1, gravity: "center" })],
      { spacing: "md", alignItems: "center" }))
    : [footnote(SC.w4)];
}

/** Return tile of a name without two years of prices: [label, return, note]. `growth` = last / first adjusted close. */
export function sinceFirstBar([growth, years]: [number, number], listed: string | null): [string, number, string] {
  const from = listed ? SC.w5 : SC.w6;
  if (years >= 1) return [`${from}年化`, growth ** (1 / years) - 1, `${years.toFixed(1)} 年`];
  const months = Math.round(years * 12);
  return [`${from}累計`, growth - 1, tF(SC.ta,months ? tF(SC.t0,months) : SC.w7)];
}
