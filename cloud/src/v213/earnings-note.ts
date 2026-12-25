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
  if (value === false || dayUtcMs(expiry) === null) return null;
  const next = current(value, now);
  if (!next) return "財報日未知";
  const [date, estimated] = next;
  if (date <= expiry) return `到期前有財報（${monthDay(date)}${estimated ? " 預估" : ""}）`;
  const gap = (dayUtcMs(date)! - dayUtcMs(expiry)!) / DAY_MS;
  return estimated && gap <= EARLY_DAYS ? `財報預估 ${monthDay(date)}，離到期很近，可能提前到到期前` : null;
}

const TW_HOL = new Set((
  "2026-01-01 2026-02-16 2026-02-17 2026-02-18 2026-02-19 2026-02-20 2026-02-27 2026-04-03 2026-04-06 2026-05-01 " +
  "2026-06-19 2026-09-25 2026-10-09 2026-12-25 2027-01-01 2027-02-04 2027-02-05 2027-02-08 2027-02-09 2027-02-10 " +
  "2027-03-01 2027-04-05 2027-04-06 2027-05-03 2027-06-09 2027-09-15 2027-09-28 2027-10-11 2027-10-25 2027-12-24 2027-12-25 2027-12-31 2030-02-07"
).split(" "));
const TW_SOLAR = new Set("01-01 02-28 05-01 09-28 10-10 10-25 12-25".split(" "));
const CN_CAL = new Intl.DateTimeFormat("en-u-ca-chinese", { month: "short", day: "numeric", timeZone: "UTC" });
const cnDay = (ms: number) => CN_CAL.format(new Date(ms));
const twAprilHol = (y: number, d: number): boolean => {
  const qm = Math.floor((y - 2000) * 0.2422 + 4.81) - Math.floor((y - 2000) / 4);
  const d0 = qm === 4 && new Date(Date.UTC(y, 3, 4)).getUTCDay() !== 4 ? 3 : 4;
  const w0 = new Date(Date.UTC(y, 3, d0)).getUTCDay();
  const off = w0 === 5 ? [d0 - 1, d0] : w0 === 6 ? [d0 - 1, d0 + 2] : w0 === 0 ? [d0 + 1, d0 + 2] : [d0, d0 + 1];
  return off.includes(d);
};
const twLny = (ms: number) => /^Mo1 [1-5]$/.test(cnDay(ms)) || [1, 2, 3].some((k) => cnDay(ms + k * DAY_MS) === "Mo1 1");
const twAutoHol = (iso: string, ms: number, w: number): boolean => {
  const y = Number(iso.slice(0, 4)), md = iso.slice(5);
  if (md.startsWith("04-0") && twAprilHol(y, Number(md.slice(3)))) return true;
  const fest = (t: number) => TW_SOLAR.has(day(t).slice(5)) || /^Mo(?:5 5|8 15)$/.test(cnDay(t));
  return twLny(ms) || fest(ms) || (w === 5 && fest(ms + DAY_MS)) || (w === 1 && fest(ms - DAY_MS));
};

const TW_DAY_CACHE = new Map<string, boolean>();
const TAIFEX_EXP_CACHE = new Map<string, string | null>();
const cachePut = <V>(m: Map<string, V>, k: string, v: V, max: number): V => {
  if (m.size >= max) m.clear();
  m.set(k, v);
  return v;
};

export function isTwTradingDay(isoDay: string): boolean {
  const hit = TW_DAY_CACHE.get(isoDay);
  if (hit !== undefined) return hit;
  const ms = dayUtcMs(isoDay);
  if (ms === null) return false;
  const w = new Date(ms).getUTCDay();
  const ok = w % 6 !== 0 && !TW_HOL.has(isoDay) && (Number(isoDay.slice(0, 4)) < 2028 || !twAutoHol(isoDay, ms, w));
  return cachePut(TW_DAY_CACHE, isoDay, ok, 4096);
}

/** Expiry of a TAIFEX contract month (with TW holiday rollover): 202701 = 3rd Wed, 202701W2 / F2 = 2nd Wed / Fri, TGO = 3rd-last business day. */
export function taifexExpiry(month: string, code?: unknown): string | null {
  const isTgo = typeof code === "string" && code.toUpperCase() === "TGO";
  const ck = `${month}|${isTgo ? "T" : ""}`;
  if (TAIFEX_EXP_CACHE.has(ck)) return TAIFEX_EXP_CACHE.get(ck)!;
  const m = /^(\d{4})(0[1-9]|1[0-2])(?:([WF])([1-5]))?$/.exec(month);
  if (!m) return null;
  const y = Number(m[1]), mo = Number(m[2]), w = m[3];
  let ms: number;
  if (isTgo && !w) {
    let g = 1, q = 3, out = "";
    while (q) {
      out = day(Date.UTC(y, mo, --g));
      if (isTwTradingDay(out)) q--;
    }
    return cachePut(TAIFEX_EXP_CACHE, ck, out, 2048);
  } else {
    const first = Date.UTC(y, mo - 1, 1);
    const wait = ((w === "F" ? 5 : 3) - new Date(first).getUTCDay() + 7) % 7;
    ms = first + (wait + 7 * (Number(m[4] ?? 3) - 1)) * DAY_MS;
    if (w && new Date(ms).getUTCMonth() !== mo - 1) return cachePut(TAIFEX_EXP_CACHE, ck, null, 2048);
  }
  let out = day(ms);
  while (!isTwTradingDay(out)) {
    ms += DAY_MS;
    out = day(ms);
  }
  return cachePut(TAIFEX_EXP_CACHE, ck, out, 2048);
}
