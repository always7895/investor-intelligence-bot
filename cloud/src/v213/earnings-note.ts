// Next earnings date on company and option cards. Same rules as scripts/earnings_dates.py.
import { dayUtcMs, isFiniteNum, positiveNum } from "./shared-kit";

/** [date, 1 = estimated by the provider, 0 = confirmed]; null = no date from the source; false = a fund, which has none. */
export type NextEarnings = [string, 0 | 1] | null | false;

const DAY_MS = 864e5;
const HORIZON_DAYS = 366;
const EARLY_DAYS = 7; // estimates were up to 6 days off in the 2026-12 check against company pages
const day = (ms: number) => new Date(ms).toISOString().slice(0, 10);

/** From one Yahoo quote row (v7/finance/quote, or `quote` inside v7/finance/options). */
export function nextEarnings(quote: any, now = Date.now()): NextEarnings {
  if (quote?.quoteType === "ETF") return false;
  const offset = isFiniteNum(quote?.gmtOffSetMilliseconds) ? quote.gmtOffSetMilliseconds : 0;
  const local = (seconds: any) =>
    positiveNum(seconds) && seconds < 1e11 ? day(seconds * 1000 + offset) : null;
  const stamp = local(quote?.earningsTimestamp);
  const start = local(quote?.earningsTimestampStart);
  const end = local(quote?.earningsTimestampEnd);
  const today = day(now + offset);
  // Start is the next report. earningsTimestamp is the last one until the provider confirms the next.
  const rolled = start !== null && start > today && stamp !== null && stamp <= today;
  const last = day(now + offset + HORIZON_DAYS * DAY_MS);
  const ahead = [rolled ? null : stamp, start].filter((d): d is string => d !== null && d >= today && d <= last);
  if (!ahead.length) return null;
  return [ahead.sort()[0]!, quote.isEarningsDateEstimate !== false || start !== end ? 1 : 0];
}

/** From module calendarEvents of v10/finance/quoteSummary. It has no time zone: the UTC day is the exchange day for
 *  every date in business hours. Yahoo sends the module as null for a fund. */
export function calendarEarnings(events: any, now = Date.now()): NextEarnings {
  if (events === null) return false;
  const dates = (Array.isArray(events?.earnings?.earningsDate) ? events.earnings.earningsDate : []).map((d: any) => d?.raw ?? d);
  return nextEarnings({
    earningsTimestampStart: dates[0],
    earningsTimestampEnd: dates.at(-1),
    isEarningsDateEstimate: events?.earnings?.isEarningsDateEstimate,
  }, now);
}

/** A sealed or live value that is malformed or already past counts as unknown. */
function current(value: any, now: number): [string, 0 | 1] | null {
  if (!Array.isArray(value) || typeof value[0] !== "string" || dayUtcMs(value[0]) === null) return null;
  return value[0] < day(now) ? null : [value[0], value[1] === 0 ? 0 : 1];
}

const monthDay = (date: string) => `${Number(date.slice(5, 7))}/${Number(date.slice(8, 10))}`;

/** Company card: value for the label 下次財報. */
export function nextEarningsText(value: any, now = Date.now()): string {
  const next = current(value, now);
  return next ? `${next[0]}${next[1] ? "（預估，可能變動）" : ""}` : "財報日未知";
}

/** Option card: null when the next report is clearly after the expiry. */
export function earningsBeforeExpiry(value: any, expiry: string, now = Date.now()): string | null {
  if (value === false) return null;
  const next = current(value, now);
  if (!next) return "財報日未知";
  const [date, estimated] = next;
  if (date <= expiry) return `到期前有財報（${monthDay(date)}${estimated ? " 預估" : ""}）`;
  const gap = (dayUtcMs(date)! - dayUtcMs(expiry)!) / DAY_MS;
  return estimated && gap <= EARLY_DAYS ? `財報預估 ${monthDay(date)}，離到期很近，可能提前到到期前` : null;
}

/** Regular expiry of a TAIFEX contract month: 202701 = third Wednesday, 202701W2 / F2 = second Wednesday / Friday. */
export function taifexExpiry(month: string): string | null {
  const m = /^(\d{4})(0[1-9]|1[0-2])(?:([WF])([1-5]))?$/.exec(month);
  if (!m) return null;
  const first = Date.UTC(Number(m[1]), Number(m[2]) - 1, 1);
  const wait = ((m[3] === "F" ? 5 : 3) - new Date(first).getUTCDay() + 7) % 7;
  const out = day(first + (wait + 7 * (Number(m[4] ?? 3) - 1)) * DAY_MS);
  return out.startsWith(`${m[1]}-${m[2]}-`) ? out : null;
}
