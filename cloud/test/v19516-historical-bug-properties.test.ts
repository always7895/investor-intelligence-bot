import { describe, expect, it, vi } from "vitest";
import adrMap from "../../config/option-adr-map-v1.json";
import denylist from "../../config/denylist-v1.json";
import { assertLineMessages, flexToText } from "../src/line-messages";
import { nextEarnings } from "../src/v213/earnings-note";
import {
  buildLiveGlobalCompanyMessages,
  fetchLiveGlobalEquity,
  liveEstimate,
  liveOptionCycle,
  liveSignals,
  parseFundamentals,
  parseRssNews,
  resolveGlobalOptionsLive,
  scoreEdgeSerenity,
  serenityQuickScreen,
} from "../src/v213/global-live";
import {
  buildMacroTop5OverviewFlex,
  formatFredLine,
  v342MacroLineAnswer,
} from "../src/v213/macro-products";
import { bsPriceDelta, chooseIdeas, cspBuffettGuard } from "../src/v213/option-ideas";
import {
  buildCoveredCallMessages,
  isPendingDealTarget,
  loadOptionCycle,
  manualOptionQuoteAnswer,
} from "../src/v213/options-products";
import {
  bnkCatalog,
  clearSealMemo,
  isPublicCitationUrl,
  parseQuery,
  splitLineText,
} from "../src/v213/shared-kit";
import { handleV342Line } from "../src/v213/v342-line";
import { v342QueryKind } from "../src/v213/v342-sec-growth";
import { CODE_RE, resolveLookup } from "../src/v213/v348-lookup";
import {
  buildBottleneckTopicMessages,
  chokeFor,
  gt20Text,
  parseV351CompanyDeepFor,
  sealedGlobalCard,
} from "../src/v213/v352-ux";
import {
  FRIEND,
  GENERATED,
  NOW,
  kvOf,
  lineWorld,
  memCache,
  sealedStore,
  stubCaches,
  viewModels,
} from "./test-harness";

const lcg = (seed: number) => () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
const randInt = (next: () => number, lo: number, hi: number) => lo + Math.floor(next() * (hi - lo + 1));
const pick = <T>(next: () => number, xs: readonly T[]): T => xs[Math.floor(next() * xs.length)]!;
const toPlain = (msgs: any[]) => flexToText(msgs).map((m: any) => m.text).join("\n");

const tsItem = (d: string, v: number, c = "USD") => ({ asOfDate: d, reportedValue: { raw: v }, currencyCode: c });
const tsSeries = (type: string, rows: [string, number, string?][]) => ({
  meta: { type: [type] },
  [type]: rows.map(([d, v, c]) => tsItem(d, v, c ?? "USD")),
});

const makeCallLeg = (spot: number, strike: number, dte: number, iv = 0.4, spreadMult = 0.04) => {
  const res = bsPriceDelta(spot, strike, Math.max(dte, 1) / 365, iv, false, 0.04);
  const mid = res ? res[0]! : 1;
  const bid = Math.max(0.05, Number((mid * (1 - spreadMult)).toFixed(2)));
  const ask = Number(Math.max(bid + 0.02, mid * (1 + spreadMult)).toFixed(2));
  return { strike, bid, ask, impliedVolatility: iv, openInterest: 500, volume: 120, contractSize: "REGULAR" };
};

const makePutLeg = (spot: number, strike: number, dte: number, iv = 0.4, spreadMult = 0.04) => {
  const res = bsPriceDelta(spot, strike, Math.max(dte, 1) / 365, iv, true, 0.04);
  const mid = res ? res[0]! : 1;
  const bid = Math.max(0.05, Number((mid * (1 - spreadMult)).toFixed(2)));
  const ask = Number(Math.max(bid + 0.02, mid * (1 + spreadMult)).toFixed(2));
  return { strike, bid, ask, impliedVolatility: iv, openInterest: 500, volume: 120, contractSize: "REGULAR" };
};

const makeMacroCard = (rank: number) => ({
  rank,
  industry_id: `ind_${rank}`,
  industry_name: `測試產業${rank}（Test Industry ${rank}）`,
  current_state: "擴張中",
  outlook_12_36m: "未來三年需求穩步擴張",
  demand_drivers: ["AI 算力建設", "雲端資本支出"],
  supply_constraint_chokepoint: "先進製程與封裝產能受限",
  pricing: "供不應求帶動報價上揚",
  value_chain_position: "上游核心設備與材料",
  beneficiaries_key_suppliers: ["NVDA", "TSM"],
  catalysts: { m6: "財報季驗證", y1: "新產能開出", y2: "次世代平台放量" },
  risks_lifecycle: "資本支出放緩與庫存調整風險",
  opportunity_score: Math.max(10, 95 - rank * 2),
  confidence: { data_completeness: 0.9, source_independence: 0.85, verification_status: "verified" },
  growth: {
    rate_pct: 28.5 - rank * 0.5,
    units: "% YoY",
    period: "2026 Q3",
    type: "actual",
    publisher: "SEC",
    date: "2026-11-15",
    source_id: "sec-xbrl-frames-revenue",
    raw_passage: "Quarterly revenue across the cohort expanded year over year.",
  },
});

const buildSealedWithOptional = async (extraLazy: Record<string, any> = {}, macroDoc?: any) => {
  const store: Record<string, string> = await sealedStore({
    ...extraLazy,
    ...(macroDoc ? { "v213:macro-industry:latest": macroDoc } : {}),
  });
  if (macroDoc) {
    const cur = JSON.parse(store["snapshot:current"]!);
    store[`snapshot:${cur.run_id}:v213:macro-industry:latest`] = JSON.stringify(macroDoc);
  }
  return store;
};

describe("v19.5.16 historical bug property tests (TP-101..TP-116)", () => {
  it("TP-101 (G-05): isPublicCitationUrl malformed percent fuzz & splitLineText surrogate pair preservation", () => {
    const next = lcg(1951601);
    const badPercents = ["%E0%A4%A", "%C0%AF", "%FF", "%80%80", "%E0%80%AF", "%F4%90%80%80", "%", "%1", "%ZZ"];
    const secretKeys = ["token", "api_key", "apikey", "authorization", "password", "secret", "signature", "credential", "session", "cookie", "jwt", "auth", "key", "sig"];

    for (let i = 0; i < 200; i++) {
      const badPct = pick(next, badPercents);
      const secKey = pick(next, secretKeys);
      const malformedUrl = `https://www.sec.gov/Archives/edgar/data/${i}/${badPct}/file.htm`;
      let res = true;
      expect(() => {
        res = isPublicCitationUrl(malformedUrl);
      }).not.toThrow();
      if (badPct === "%E0%A4%A" || badPct === "%C0%AF" || badPct === "%FF" || badPct === "%80%80" || badPct === "%E0%80%AF" || badPct === "%F4%90%80%80") {
        expect(res).toBe(false);
      }

      const secretUrl = `https://www.sec.gov/report?item=${i}&${secKey}=abc123`;
      expect(isPublicCitationUrl(secretUrl)).toBe(false);
      expect(isPublicCitationUrl(`http://www.sec.gov/doc/${i}`)).toBe(false);
      expect(isPublicCitationUrl(`https://internal.local/doc/${i}`)).toBe(false);
      expect(isPublicCitationUrl(`https://user:pass@www.sec.gov/doc/${i}`)).toBe(false);

      const goodUrl = `https://www.sec.gov/Archives/edgar/data/${1000 + i}/000104581026000001/doc-${i}.htm?page=${i}`;
      expect(isPublicCitationUrl(goodUrl)).toBe(true);
    }

    const glyphs = ["A", "台", "積", "😀", "🚀", "𠀀", "𝕬", " ", "\n\n", "測試"];
    for (let i = 0; i < 200; i++) {
      const len = randInt(next, 120, 650);
      let text = "";
      for (let k = 0; k < len; k++) text += pick(next, glyphs);
      const maxLength = randInt(next, 100, 320);
      const maxMsgs = randInt(next, 1, 5);
      const chunks = splitLineText(text, maxLength, maxMsgs);
      expect(chunks.length).toBeGreaterThanOrEqual(1);
      expect(chunks.length).toBeLessThanOrEqual(maxMsgs);
      for (const c of chunks) {
        expect(c.trim().length).toBeGreaterThan(0);
        expect(c.length).toBeLessThanOrEqual(maxLength);
        const last = c.charCodeAt(c.length - 1);
        const first = c.charCodeAt(0);
        expect(last >= 0xd800 && last <= 0xdbff).toBe(false);
        expect(first >= 0xdc00 && first <= 0xdfff).toBe(false);
        expect((c as any).isWellFormed()).toBe(true);
      }
    }
  });

  it("TP-102 (G-05): nextEarnings cross-timezone midnight boundary & CODE_RE / resolveLookup / v342QueryKind", () => {
    const next = lcg(1951602);
    const offsetsH = [-8, -5, -4, 0, 1, 2, 8, 9, 13];
    for (let i = 0; i < 250; i++) {
      const offH = pick(next, offsetsH);
      const offMs = offH * 3600_000;
      // Pick UTC times around midnight (20:00..04:00) where UTC date differs from exchange local date
      const baseDay = Date.UTC(2026, randInt(next, 0, 11), randInt(next, 1, 28));
      const utcHour = pick(next, [0, 1, 2, 3, 21, 22, 23]);
      const nowMs = baseDay + utcHour * 3600_000 + randInt(next, 0, 59) * 60_000;
      const localDayOf = (ms: number) => new Date(ms + offMs).toISOString().slice(0, 10);
      const todayLocal = localDayOf(nowMs);

      // Delta in days relative to local midnight
      const deltaDays = pick(next, [-3, -1, 0, 1, 15, 366, 400]);
      const earnMs = Date.parse(`${todayLocal}T12:00:00Z`) - offMs + deltaDays * 864e5;
      const earnDayLocal = localDayOf(earnMs);
      const res = nextEarnings(
        {
          earningsTimestampStart: Math.floor(earnMs / 1000),
          earningsTimestampEnd: Math.floor(earnMs / 1000),
          gmtOffSetMilliseconds: offMs,
          isEarningsDateEstimate: false,
        },
        nowMs,
      );
      if (deltaDays < 0 || deltaDays > 366) {
        expect(res).toBeNull();
      } else {
        expect(res).toEqual([earnDayLocal, 0]);
      }

      // ETF must always return false
      expect(nextEarnings({ quoteType: "ETF", earningsTimestampStart: Math.floor(earnMs / 1000) }, nowMs)).toBe(false);
    }

    const letters = "ABCDEFGHJKLMNPQRSTUVWXYZ";
    for (let i = 0; i < 150; i++) {
      const jpCode = `${randInt(next, 100, 999)}${letters[randInt(next, 0, letters.length - 1)]}`;
      const yearCode = String(randInt(next, 1990, 2035));
      expect(CODE_RE.test(jpCode)).toBe(true);
      expect(CODE_RE.test(yearCode)).toBe(true);
      const rows = [
        { s: `${yearCode}.TW`, a: [], n: `公司${yearCode}`, x: "TWSE", c: "TWD", k: "TAIWAN", i: null, cv: 1, src: "OFFICIAL" },
        { s: `${jpCode}.T`, a: [], n: `JP${jpCode}`, x: "TSE", c: "JPY", k: "JAPAN", i: null, cv: 1, src: "OFFICIAL" },
      ];
      expect(resolveLookup(rows, yearCode, false)).toBeNull();
      expect(resolveLookup(rows, yearCode, true)?.s).toBe(`${yearCode}.TW`);
      expect(resolveLookup(rows, jpCode, false)?.s).toBe(`${jpCode}.T`);

      const q1 = v342QueryKind({ normalized: `${jpCode}.T text` });
      expect(q1).toEqual({ kind: "bare", ticker: `${jpCode}.T`, text: true });
      const q2 = v342QueryKind({ normalized: `個股 ${yearCode}` });
      expect(q2).toEqual({ kind: "company", ticker: yearCode });
    }
    expect(v342QueryKind({ normalized: "Open Text" })).toEqual({ kind: "name", ticker: "Open Text" });
  });

  it("TP-103 (G-05, G-10): assertLineMessages strict rejection & manualOptionQuoteAnswer 4-region no-arbitrage guard", () => {
    const next = lcg(1951603);
    const spaces = ["", " ", "   ", "\t\n  "];
    for (let i = 0; i < 150; i++) {
      const ws = pick(next, spaces);
      const longLabel = "A".repeat(randInt(next, 41, 80));
      const mode = i % 5;
      const badMsgs =
        mode === 0
          ? [{ type: "text", text: ws }]
          : mode === 1
            ? [{ type: "flex", altText: "ok", contents: { type: "carousel", contents: [{ type: "bubble", body: { type: "box", layout: "vertical", contents: [{ type: "text", text: ws }] } }] } }]
            : mode === 2
              ? [{ type: "flex", altText: "ok", contents: { type: "carousel", contents: [{ type: "bubble", body: { type: "box", layout: "vertical", contents: [{ type: "button", action: { type: "message", label: longLabel, text: "ok" } }] } }] } }]
              : mode === 3
                ? [{ type: "text", text: "x".repeat(4901) }]
                : Array.from({ length: 6 }, () => ({ type: "text", text: "ok" }));
      expect(() => assertLineMessages(badMsgs)).toThrow();
    }

    for (let i = 0; i < 250; i++) {
      const isPut = i % 2 === 1;
      const spot = Number((20 + next() * 400).toFixed(2));
      const dte = randInt(next, 7, 180);
      const region = i % 4;
      const strike = isPut
        ? Number((spot * (0.7 + next() * 0.6)).toFixed(2))
        : Number((spot * (0.7 + next() * 0.6)).toFixed(2));
      const intr = Math.max(isPut ? strike - spot : spot - strike, 0);
      const zv = bsPriceDelta(spot, strike, dte / 365, 0, isPut)?.[0] ?? intr;

      if (region === 0) {
        // Invalid arbitrage upper bound or inverted bid/ask
        const upper = isPut ? strike : spot;
        const badAsk = Number((upper + 0.5 + next() * 5).toFixed(2));
        const badBid = Number(Math.max(0, badAsk - 1).toFixed(2));
        const ans = manualOptionQuoteAnswer(
          `期權試算 ticker=NVDA type=${isPut ? "put" : "call"} spot=${spot} strike=${strike} bid=${badBid} ask=${badAsk} dte=${dte}`,
        );
        expect(ans).not.toBeNull();
        expect(ans!).not.toContain("【NVDA】");
        expect(ans!).toContain(isPut ? "賣權權利金不得大於或等於履約價" : "買權權利金不得大於或等於現價");
      } else if (region === 1 && intr >= 2) {
        // Below intrinsic
        const bid = Number((intr * 0.4).toFixed(2));
        const ask = Number((intr * 0.7).toFixed(2));
        const ans = manualOptionQuoteAnswer(
          `期權試算 ticker=NVDA type=${isPut ? "put" : "call"} spot=${spot} strike=${strike} bid=${bid} ask=${ask} dte=${dte}`,
        );
        expect(ans!).toContain("【NVDA】");
        expect(ans!).toContain("中價低於內含價值");
        expect(ans!).not.toMatch(/NaN|Infinity|-0\.00%/);
      } else if (region === 2 && !isPut && zv > intr + 0.2 && zv < spot - 1) {
        // Between intrinsic and discounted zero-vol lower bound (ITMs for calls with r=0.04)
        const midTarget = (intr + zv) / 2;
        const bid = Number(Math.max(0.01, midTarget - 0.02).toFixed(2));
        const ask = Number((midTarget + 0.02).toFixed(2));
        if (ask < spot && (bid + ask) / 2 >= intr && (bid + ask) / 2 <= zv) {
          const ans = manualOptionQuoteAnswer(
            `期權試算 ticker=NVDA type=call spot=${spot} strike=${strike} bid=${bid} ask=${ask} dte=${dte}`,
          );
          expect(ans!).toContain("【NVDA】");
          expect(ans!).toContain("零波動率折現下限");
          expect(ans!).not.toMatch(/NaN|Infinity|-0\.00%/);
        }
      } else {
        // Normal OTM/ATM option with valid BS price
        const iv = 0.25 + next() * 0.5;
        const fair = bsPriceDelta(spot, strike, dte / 365, iv, isPut)?.[0] ?? 1;
        const upper = isPut ? strike : spot;
        if (fair > zv + 0.15 && fair * 1.05 < upper) {
          const bid = Number(Math.max(0.05, fair * 0.95).toFixed(2));
          const ask = Number((fair * 1.05).toFixed(2));
          if (ask < upper && bid <= ask) {
            const ans = manualOptionQuoteAnswer(
              `期權試算 ticker=NVDA type=${isPut ? "put" : "call"} spot=${spot} strike=${strike} bid=${bid} ask=${ask} dte=${dte}`,
            );
            expect(ans!).toContain("【NVDA】");
            expect(ans!).not.toMatch(/NaN|Infinity|-0\.00%/);
          }
        }
      }
    }
  });

  it("TP-104 (G-06): liveEstimate 104-week annual bridge, loss multiple cap, and overvalued compression fallback", () => {
    const next = lcg(1951604);
    const makeWeeklyCloses = (endIso: string, weeks: number, fn: (idx: number) => number): [string, number][] => {
      const endMs = Date.parse(`${endIso}T00:00:00Z`);
      const out: [string, number][] = [];
      for (let w = weeks - 1; w >= 0; w--) {
        const d = new Date(endMs - w * 7 * 864e5).toISOString().slice(0, 10);
        out.push([d, Math.max(0.5, fn(weeks - 1 - w))]);
      }
      return out;
    };

    for (let i = 0; i < 150; i++) {
      const mode = i % 3;
      const g = -0.15 + next() * 0.65;
      const sharesYoy = -0.05 + next() * 0.25;
      const sr = 1 / (1 + Math.max(-0.15, Math.min(0.35, sharesYoy)));
      const revTtm = 1000 + next() * 4000;

      if (mode === 0) {
        // Non-US annual-report bridge (no 4 consecutive quarters, uses arRows + 1..2 quarters)
        const basePx = 50 + next() * 100;
        const closesW = makeWeeklyCloses("2026-11-20", 90, (k) => basePx * (0.9 + 0.002 * k + 0.02 * Math.sin(k / 4)));
        const eq = {
          sym: `JP${i}.T`,
          px: closesW.at(-1)![1],
          ccy: "JPY",
          date: "2026-11-20",
          hv60: 0.32,
          closesW,
          fin: {
            ccy: "JPY",
            asOf: "2026-09-30",
            revTtm,
            revYoy: g,
            sharesYoy,
            ni: revTtm * 0.12,
            qr: [{ d: "2026-06-30", v: revTtm * 0.26 }],
            arRows: [
              { d: "2024-03-31", v: revTtm * 0.8 },
              { d: "2025-03-31", v: revTtm * 0.9 },
              { d: "2026-03-31", v: revTtm * 0.96 },
            ],
          },
        };
        const est = liveEstimate(eq);
        if (est.p12 !== null) {
          expect(est.p12).toBeGreaterThanOrEqual(-80);
          expect(est.p12).toBeLessThanOrEqual(300);
          if (est.pLo !== null && est.pHi !== null) {
            expect(est.pLo).toBeLessThanOrEqual(est.p12 + 1e-9);
            expect(est.p12).toBeLessThanOrEqual(est.pHi + 1e-9);
          }
        }
      } else if (mode === 1) {
        // Loss-making company with depressed current P/S (mRaw >> 1): must NOT expand multiple (> 1.0)
        const closesW = makeWeeklyCloses("2026-11-20", 90, (k) => (k < 88 ? 200 : 80));
        const eq = {
          sym: `LOSS${i}`,
          px: 80,
          ccy: "USD",
          date: "2026-11-20",
          hv60: 0.45,
          closesW,
          fin: {
            ccy: "USD",
            asOf: "2026-09-30",
            revTtm,
            revYoy: Math.max(0.05, g),
            sharesYoy,
            ni: -Math.abs(revTtm * 0.1),
            qr: [
              { d: "2025-09-30", v: revTtm / 4 },
              { d: "2025-12-31", v: revTtm / 4 },
              { d: "2026-03-31", v: revTtm / 4 },
              { d: "2026-06-30", v: revTtm / 4 },
              { d: "2026-09-30", v: revTtm / 4 },
            ],
            arRows: [{ d: "2024-12-31", v: revTtm }, { d: "2025-12-31", v: revTtm }],
          },
        };
        const est = liveEstimate(eq);
        const cap = ((1 + Math.max(0.05, g)) * sr - 1) * 100;
        if (est.p12 !== null) {
          expect(est.p12).toBeLessThanOrEqual(cap + 0.15);
        }
      } else {
        // Overvalued stock (current price 3x historical median) with huge IQR dispersion forcing fallback:
        // fallback MUST still compress by m50 < 1 (pB === "A"), not snap back to mf = 1!
        const closesW = makeWeeklyCloses("2026-11-20", 90, (k) => (k === 89 ? 300 : k % 2 === 0 ? 40 : 160));
        const eq = {
          sym: `OVER${i}`,
          px: 300,
          ccy: "USD",
          date: "2026-11-20",
          hv60: 0.4,
          closesW,
          fin: {
            ccy: "USD",
            asOf: "2026-09-30",
            revTtm,
            revYoy: 0.2,
            sharesYoy: 0,
            ni: revTtm * 0.15,
            qr: [],
            arRows: [
              { d: "2024-03-31", v: revTtm },
              { d: "2025-03-31", v: revTtm },
              { d: "2026-03-31", v: revTtm },
            ],
          },
        };
        const est = liveEstimate(eq);
        expect(est.pB).toBe("A");
        expect(est.p12).not.toBeNull();
        expect(est.p12!).toBeLessThan(20);
      }
    }
    expect(liveEstimate({ sym: "SPY", type: "ETF" }).p12).toBeNull();
  });

  it("TP-105 (G-07): parseFundamentals Buffett moat, omitted TotalDebt, negative equity, missing SBC, & stale EBIT guards", () => {
    const next = lcg(1951605);
    for (let i = 0; i < 250; i++) {
      const revQ = 100 + next() * 900;
      const assets = revQ * 8;
      const omitDebtHighLev = i % 5 === 0;
      const negEqCase = i % 5 === 1;
      const noSbcCase = i % 5 === 2;
      const staleEbitCase = i % 5 === 3;
      const synthGmCase = i % 5 === 4;

      const eqVal = negEqCase ? -assets * 0.15 : omitDebtHighLev ? assets * 0.2 : assets * 0.65;
      const qDates = ["2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"];
      const result: any[] = [
        tsSeries("quarterlyTotalRevenue", qDates.map((d) => [d, revQ])),
        tsSeries("quarterlyGrossProfit", qDates.map((d) => [d, synthGmCase ? revQ : revQ * 0.6])),
        ...(synthGmCase ? [] : [tsSeries("quarterlyCostOfRevenue", qDates.map((d) => [d, revQ * 0.4]))]),
        tsSeries("quarterlyOperatingCashFlow", qDates.map((d) => [d, revQ * 0.35])),
        tsSeries("quarterlyCapitalExpenditure", qDates.map((d) => [d, -revQ * 0.05])),
        tsSeries("quarterlyNetIncome", qDates.map((d) => [d, revQ * 0.2])),
        tsSeries("quarterlyTotalAssets", [["2026-09-30", assets]]),
        tsSeries("quarterlyStockholdersEquity", [["2026-09-30", eqVal]]),
        tsSeries("quarterlyCashCashEquivalentsAndShortTermInvestments", [["2026-09-30", assets * 0.3]]),
        ...(omitDebtHighLev ? [] : [tsSeries("quarterlyTotalDebt", [["2026-09-30", assets * 0.05]])]),
        ...(noSbcCase ? [] : [tsSeries("quarterlyStockBasedCompensation", qDates.map((d) => [d, revQ * 0.04]))]),
        ...(staleEbitCase
          ? [tsSeries("annualOperatingIncome", [["2024-12-31", revQ * 1.1]])]
          : [tsSeries("quarterlyOperatingIncome", qDates.map((d) => [d, revQ * 0.28]))]),
      ];

      const fin = parseFundamentals({ timeseries: { result } }, 100, "USD", `TST${i}`);
      expect(fin).not.toBeNull();
      for (const v of Object.values(fin!)) {
        if (typeof v === "number") expect(Number.isFinite(v)).toBe(true);
      }

      if (omitDebtHighLev) {
        // High liabilities (> 50% assets) without TotalDebt must NOT assume debtEff = 0
        expect(fin!.debtEff).toBeNull();
      }
      if (negEqCase) {
        expect(fin!.negEq).toBe(true);
        const scr = serenityQuickScreen({ sym: `TST${i}`, px: 100, ccy: "USD", fin });
        expect(scr.lines.join("\n")).not.toContain("負投入資本（現金堡壘）");
        if (fin!.negIc) expect(scr.lines.join("\n")).toContain("負投入資本（負權益）");
      }
      if (noSbcCase) {
        expect(fin!.sbc).toBeNull();
        expect(fin!.ownerFcfm).toBeNull();
        expect(fin!.ownerFcfNi).toBeNull();
        const scr = serenityQuickScreen({ sym: `TST${i}`, px: 100, ccy: "USD", sector: "Technology", industry: "Software - Infrastructure", fin });
        expect(scr.lines.join("\n")).not.toContain("真實 40 法則");
      }
      if (staleEbitCase) {
        expect(fin!.opAmt).toBeNull();
        expect(fin!.roic).toBeNull();
      }
      if (synthGmCase) {
        expect(fin!.gm).toBeNull();
        expect(fin!.forensicFlags).toContain("SYNTHETIC_GM_VOIDED");
      }
    }
  });

  it("TP-106 (G-08, G-10): chokeFor 1:1 no-leak, balanced pagination for 0..25 overflow, dy=0 & PE>1000 display", () => {
    const macroChokes = (bnkCatalog as any).macro_chokepoints as Record<string, string>;
    for (const [id, expected] of Object.entries(macroChokes)) {
      expect(chokeFor("無關描述", id)).toBe(expected);
    }
    // Single ticker in unrelated text must NOT leak any topic chokepoint
    expect(chokeFor("NVDA 單一公司描述", "unknown_id_xyz")).toBeNull();
    expect(chokeFor("無任何代碼的文字", "unknown_id_xyz")).toBeNull();

    // Exhaustive 0..25 overflow balanced pagination
    for (let ovCount = 0; ovCount <= 25; ovCount++) {
      const overview = {
        title: "TOP5產業總覽",
        generated_at: "2026-11-22T18:00:00Z",
        horizon: "12-36M",
        industries: Array.from({ length: 5 }, (_, i) => makeMacroCard(i + 1)),
        ...(ovCount > 0 ? { overflow_industries: Array.from({ length: ovCount }, (_, i) => makeMacroCard(i + 6)) } : {}),
      };
      const msgs = buildMacroTop5OverviewFlex(overview);
      assertLineMessages(msgs);
      const flat = toPlain(msgs);
      for (let r = 1; r <= 5 + ovCount; r++) {
        expect(flat).toContain(`測試產業${r}`);
      }
      // Check overflow pages are balanced (no 1-item orphan page when ovCount > 15)
      if (ovCount > 15) {
        const allBubbles = msgs.flatMap((m: any) => m.contents.contents);
        const ovBubbles = allBubbles.slice(6); // overview + 5 top cards precede overflow pages
        expect(ovBubbles.length).toBe(Math.ceil(ovCount / 10));
        const counts = ovBubbles.map((b: any) =>
          b.body.contents.filter((n: any) => n.action?.type === "message").length,
        );
        expect(Math.min(...counts)).toBeGreaterThanOrEqual(5);
        expect(counts.reduce((a: number, b: number) => a + b, 0)).toBe(ovCount);
        expect(Math.max(...counts) - Math.min(...counts)).toBeLessThanOrEqual(2);
      }
    }

    // Top20 PE display (normal, >=80, >1000, loss, near-zero) & dy=0 vs null distinction
    const vmPe = {
      generated_at: "2026-11-22T18:00:00Z",
      gt20: {
        v: 1,
        asof: "2026-11-22",
        rows: [
          [1, "AAA", "US", 0.5, "A", "T", null, "產業A"],
          [2, "BBB", "US", 0.4, "A", "T", null, "產業B"],
          [3, "CCC", "US", 0.3, "A", "T", null, "產業C"],
          [4, "DDD", "US", 0.2, "A", "T", null, "產業D"],
        ],
      },
      x: {
        AAA: { pe: 25.4 },
        BBB: { pe: 120.7 },
        CCC: { peR: "近四季虧損" },
        DDD: { peR: "近四季獲利接近零" },
      },
    };
    const topTxt = gt20Text(vmPe)[0]!.text;
    expect(topTxt).toContain("PE 25.4");
    expect(topTxt).toContain("PE 121");
    expect(topTxt).toContain("近四季淨損");
    expect(topTxt).toContain("PE>1000倍");

    // Live company card: dy=0 renders "0%", distinct from dy=null ("未配息"), and mcap/ni>=1000 renders pe_over
    const zeroDivCard = toPlain(
      buildLiveGlobalCompanyMessages({
        sym: "2330.TW", name: "TSMC", px: 1000, ccy: "TWD", date: "2026-11-22", exch: "TWSE",
        d1: 0.01, r6: 0.1, r1: 0.2, r2: 0.15, lo52: 800, hi52: 1100, hv20: 0.25, hv60: 0.28,
        fin: null, edge: { tw: { pe: 20, pb: 5, yieldPct: 0, revYoYPct: 15, revMoMPct: 2, ytdYoYPct: 18, revMonth: "11510", grossPct: 55, opMarginPct: 45 } },
      }),
    );
    const nullDivCard = toPlain(
      buildLiveGlobalCompanyMessages({
        sym: "2330.TW", name: "TSMC", px: 1000, ccy: "TWD", date: "2026-11-22", exch: "TWSE",
        d1: 0.01, r6: 0.1, r1: 0.2, r2: 0.15, lo52: 800, hi52: 1100, hv20: 0.25, hv60: 0.28,
        fin: null, edge: { tw: { pe: 20, pb: 5, yieldPct: null, revYoYPct: 15, revMoMPct: 2, ytdYoYPct: 18, revMonth: "11510", grossPct: 55, opMarginPct: 45 } },
      }),
    );
    expect(zeroDivCard).toContain("0%");
    expect(nullDivCard).not.toContain("殖利率\n0%");

    const hugePeCard = toPlain(
      buildLiveGlobalCompanyMessages({
        sym: "TINYNI", name: "Tiny Earnings Co", px: 100, ccy: "USD", date: "2026-11-22", exch: "NASDAQ",
        d1: 0, r6: 0.1, r1: 0.2, r2: 0.1, lo52: 80, hi52: 120, hv20: 0.3, hv60: 0.3,
        fin: { asOf: "2026-09-30", ccy: "USD", mcap: 5e10, ni: 1e6, revTtm: 1e9, ttm: true }, edge: null,
      }),
    );
    expect(hugePeCard).toContain("大於 1000x");
  });

  it("TP-107 (G-11): parseRssNews adversarial XML/CDATA/entities & 100% denylist-v1.json closure", () => {
    const next = lcg(1951607);
    const denyReList = denylist.words.map((w) => new RegExp(w, "i"));
    const denyTriggers = [
      "Score", "price target", "target price", "目標價", "成長分", "機會分", "分數", "評分",
      "爆發力", "Monopoly", "EPS 情境", "EPS情境", "2Y CAGR",
    ];
    const quoteBoilerplate = ["Stock Price", "Share Price", "Stock Quote", "Quote & History"];
    const cleanTitles = [
      "TSMC expands 2nm wafer fab capacity in Hsinchu",
      "ASML delivers High-NA EUV lithography system",
      "NVIDIA ships Blackwell rack systems to hyperscalers",
      "Micron increases HBM3E supply for data centers",
    ];

    for (let i = 0; i < 200; i++) {
      const trig = pick(next, denyTriggers);
      const quoteTrig = pick(next, quoteBoilerplate);
      const clean = pick(next, cleanTitles);
      const wrapCdata = i % 2 === 0;
      const badItem = `<item><title>${wrapCdata ? `<![CDATA[${trig} &amp; &#x27;alert&#99999999;\x00\x07]]>` : `${trig} update`}</title><pubDate>Fri, 20 Nov 2026 14:00:00 GMT</pubDate><source>Media${i}</source></item>`;
      const badQuoteItem = `<item><title>${clean} ${quoteTrig}</title><pubDate>Fri, 20 Nov 2026 14:00:00 GMT</pubDate><source>Yahoo</source></item>`;
      const badSrcItem = `<item><title>${clean}</title><pubDate>Fri, 20 Nov 2026 14:00:00 GMT</pubDate><source>${trig} Research</source></item>`;
      const brokenDateItem = `<item><title>${clean}</title><pubDate>NOT-A-DATE</pubDate><source>Reuters</source></item>`;
      const goodItem = `<item><title>${wrapCdata ? `<![CDATA[${clean} &amp; Co - Reuters]]>` : `${clean} - Reuters`}</title><pubDate>Fri, 20 Nov 2026 14:00:00 GMT</pubDate><source>Reuters</source></item>`;
      const malformedTail = i % 3 === 0 ? "<item><title>Unclosed" : "";
      const xml = `<rss><channel>${badItem}${badQuoteItem}${badSrcItem}${brokenDateItem}${goodItem}${malformedTail}</channel></rss>`;

      let items: any[] = [];
      expect(() => {
        items = parseRssNews(xml);
      }).not.toThrow();
      expect(items.length).toBe(1);
      for (const it of items) {
        expect(it.d).toMatch(/^\d{4}-\d{2}-\d{2}$/);
        expect(it.t.length).toBeLessThanOrEqual(46);
        expect(it.src.length).toBeLessThanOrEqual(24);
        expect(/[\x00-\x1f]/.test(it.t)).toBe(false);
        for (const re of denyReList) {
          expect(re.test(it.t)).toBe(false);
          expect(re.test(it.src)).toBe(false);
        }
      }
    }
  });

  it("TP-108 (CE-15-12, CE-15-13): formatFredLine zero -0.00%, VIX inversion display consistency, net_liquidity_b", () => {
    const next = lcg(1951608);
    // Exact historical counterexamples
    expect(formatFredLine({ dfii10: -0.001 })).toBe("10Y實質利率 0.00%");
    expect(formatFredLine({ dfii10: -0.0049 })).toBe("10Y實質利率 0.00%");
    expect(formatFredLine({ vix_ratio: 1.004 })).toBe("VIX/3M 1.00（正價差）");
    expect(formatFredLine({ vix_ratio: 1.006 })).toBe("VIX/3M 1.01（倒掛警訊）");
    expect(formatFredLine({ net_liquidity_b: 5899.2, net_liq_4w_pct: -0.01 })).toContain("Fed淨流動性 $5.90T（4週 0.0%）");

    for (let i = 0; i < 300; i++) {
      const dfii10 = i < 60 ? (next() - 0.5) * 0.02 : (next() - 0.3) * 35;
      const vixRatio = i < 100 ? 0.98 + next() * 0.04 : next() * 6 - 0.5;
      const hyOas = next() * 55 - 2;
      const semiIp = next() * 700 - 150;
      const netLiq = next() * 60000 - 1000;
      const netLiq4w = i < 60 ? (next() - 0.5) * 0.1 : (next() - 0.5) * 220;
      const fr = {
        dfii10: i % 17 === 0 ? NaN : dfii10,
        vix_ratio: i % 19 === 0 ? Infinity : vixRatio,
        hy_oas: hyOas,
        hy_date: "2026-11-20",
        semi_ip_yoy: semiIp,
        semi_ip_date: "2026-10-01",
        net_liquidity_b: netLiq,
        net_liq_4w_pct: netLiq4w,
      };
      const line = formatFredLine(fr);
      if (line === null) continue;
      expect(line).not.toMatch(/-0\.0+%/);
      expect(line).not.toMatch(/NaN|Infinity/);
      const vm = /VIX\/3M (\d+\.\d{2})（(倒掛警訊|正價差)）/.exec(line);
      if (vm) {
        const shown = Number(vm[1]);
        expect(shown).toBeGreaterThanOrEqual(0);
        if (vm[2] === "倒掛警訊") expect(shown).toBeGreaterThan(1.0);
        else expect(shown).toBeLessThanOrEqual(1.0);
      }
    }
  });

  it("TP-109 (CE-15-14, CE-15-15, CE-15-22): liveSignals & scoreEdgeSerenity FX calibration, overflow defense & NaN isomorphism", async () => {
    const next = lcg(1951609);
    // Exact CE-15-14 & CE-15-15 counterexamples
    const ovfFin = {
      mcap: 1e308, debt: 1e308, cash: 0, revTtm: 100, gm: 0.5, revYoy: 0.1, revYoyQ: 0.1,
      revYoyPrevQ: 0.1, fcfm: 0.2, nm: 0.15, sharesYoy: 0, revA: [80, 90, 100], opA: [20, 22, 25],
    };
    expect(liveSignals(ovfFin, { opMargin: 0.25, marginDelta: 0.01 }, [], false).bad).not.toContain("VALUATION_OVERHEATED");
    const sOvf = scoreEdgeSerenity({ ...ovfFin, symbol: "OVF", revenue: ovfFin.revA, operatingIncome: ovfFin.opA, fcf: ovfFin.fcfm, netIncome: ovfFin.nm, grossMargin: ovfFin.gm, sharesYoY: 0 });
    const sBase = scoreEdgeSerenity({ ...ovfFin, mcap: 500, debt: 0, symbol: "OVF", revenue: ovfFin.revA, operatingIncome: ovfFin.opA, fcf: ovfFin.fcfm, netIncome: ovfFin.nm, grossMargin: ovfFin.gm, sharesYoY: 0 });
    expect(sOvf.score).toBe(sBase.score);

    const ccys = ["USD", "HKD", "TWD", "GBP", "EUR", "JPY", "CNY"];
    for (let i = 0; i < 300; i++) {
      const reportCcy = pick(next, ccys);
      const quoteCcy = i % 3 === 0 ? reportCcy : pick(next, ccys);
      const converted = quoteCcy === reportCcy || i % 4 === 0;
      const revTtm = 1e8 + next() * 5e9;
      const gm = 0.2 + next() * 0.6;
      const mcap = i % 15 === 0 ? 1e308 : revTtm * gm * (5 + next() * 55);
      const debt = i % 15 === 0 ? 1e308 : revTtm * next() * 0.5;
      const cash = revTtm * next() * 0.3;
      const revYoy = i % 5 === 0 ? NaN : -0.1 + next() * 0.9;
      const fin = {
        ccy: reportCcy,
        quoteCcy,
        ...(converted ? { mcapCcy: reportCcy } : {}),
        mcap,
        debt,
        cash,
        revTtm,
        gm,
        revYoy,
        revYoyQ: revYoy,
        revYoyPrevQ: Number.isFinite(revYoy) ? revYoy : 0.2,
        fcfm: 0.15,
        ownerFcfm: 0.10,
        nm: 0.12,
        sharesYoy: 0.01,
        revA: [revTtm * 0.7, revTtm * 0.85, revTtm],
        opA: [revTtm * 0.14, revTtm * 0.18, revTtm * 0.22],
      };

      const sig = liveSignals(fin, { opMargin: 0.22, marginDelta: 0.01 }, [], false);
      const overheated = sig.bad.includes("VALUATION_OVERHEATED");

      // Overflow or unconverted cross-currency must NEVER trigger VALUATION_OVERHEATED
      if (i % 15 === 0 || (!converted && quoteCcy !== reportCcy)) {
        expect(overheated).toBe(false);
      }

      // Semantic isomorphism between liveSignals and scoreEdgeSerenity (including revYoy = NaN!)
      const sWith = scoreEdgeSerenity({
        ...fin, symbol: `ISO${i}`, reportCcy, revenue: fin.revA, operatingIncome: fin.opA,
        fcf: fin.fcfm, netIncome: fin.nm, grossMargin: fin.gm, sharesYoY: fin.sharesYoy,
      });
      const sCheap = scoreEdgeSerenity({
        ...fin, mcap: revTtm * gm * 2, debt: 0, cash: 0, symbol: `ISO${i}`, reportCcy, revenue: fin.revA, operatingIncome: fin.opA,
        fcf: fin.fcfm, netIncome: fin.nm, grossMargin: fin.gm, sharesYoY: fin.sharesYoy,
      });
      if (sCheap.score !== null && sWith.score !== null && sCheap.score >= 10 && sCheap.score <= 94) {
        if (overheated) expect(sWith.score).toBeLessThan(sCheap.score);
        else expect(sWith.score).toBe(sCheap.score);
      }
    }

    // Live FX conversion inside fetchLiveGlobalEquity (success vs fail-closed)
    const pairs: [string, string, string, number, number][] = [
      ["0700.HK", "HKD", "CNY", 7.8, 7.2],
      ["9988.HK", "HKD", "CNY", 7.8, 7.25],
      ["ASML.AS", "EUR", "USD", 0.92, 1.0],
    ];
    for (const [sym, qCcy, rCcy, rQ, rR] of pairs) {
      for (const fxOk of [true, false]) {
        stubCaches();
        const ts = Array.from({ length: 40 }, (_, k) => Math.floor(NOW / 1000) - (40 - k) * 86400);
        const cl = ts.map((_, k) => 100 + k * 0.5);
        const rawMcap = 4e11;
        const fetchFn = async (u: string) => {
          if (u.includes("fc.yahoo.com")) return new Response("", { status: 200, headers: { "set-cookie": "A1=x; Path=/" } });
          if (u.includes("getcrumb")) return new Response("crumb99999", { status: 200 });
          if (u.includes("/v8/finance/chart/") && !u.includes("=X") && !u.includes("%3DX")) {
            return new Response(JSON.stringify({
              chart: { result: [{ meta: { currency: qCcy, regularMarketPrice: 120, shortName: sym, regularMarketTime: ts.at(-1) }, timestamp: ts, indicators: { quote: [{ close: cl }], adjclose: [{ adjclose: cl }] } }] },
            }), { status: 200 });
          }
          if (u.includes("/fundamentals-timeseries/")) {
            return new Response(JSON.stringify({
              timeseries: {
                result: [
                  tsSeries("quarterlyTotalRevenue", [["2025-12-31", 1e10, rCcy], ["2026-03-31", 1e10, rCcy], ["2026-06-30", 1e10, rCcy], ["2026-09-30", 1e10, rCcy]]),
                  tsSeries("quarterlyGrossProfit", [["2025-12-31", 5e9, rCcy], ["2026-03-31", 5e9, rCcy], ["2026-06-30", 5e9, rCcy], ["2026-09-30", 5e9, rCcy]]),
                  tsSeries("quarterlyCostOfRevenue", [["2025-12-31", 5e9, rCcy], ["2026-03-31", 5e9, rCcy], ["2026-06-30", 5e9, rCcy], ["2026-09-30", 5e9, rCcy]]),
                  tsSeries("quarterlyTotalDebt", [["2026-09-30", 2e9, rCcy]]),
                  tsSeries("quarterlyCashAndCashEquivalents", [["2026-09-30", 5e9, rCcy]]),
                ],
              },
            }), { status: 200 });
          }
          if (u.includes("/v10/finance/quoteSummary/")) {
            return new Response(JSON.stringify({
              quoteSummary: { result: [{ summaryDetail: { marketCap: { raw: rawMcap }, currency: qCcy }, financialData: { financialCurrency: rCcy } }] },
            }), { status: 200 });
          }
          if (u.includes("frankfurter.dev")) {
            return fxOk
              ? new Response(JSON.stringify({ rates: { [qCcy]: rQ, [rCcy]: rR } }), { status: 200 })
              : new Response("down", { status: 503 });
          }
          return new Response("{}", { status: 404 });
        };
        const eq = await fetchLiveGlobalEquity({ V342_GLOBAL_LIVE_ENABLED: "true" }, sym, fetchFn, true);
        expect(eq?.fin).not.toBeNull();
        expect(eq.fin.quoteCcy).toBe(qCcy);
        if (fxOk) {
          expect(eq.fin.mcapCcy).toBe(rCcy);
          expect(eq.fin.mcap).toBeCloseTo(rawMcap * (rR / rQ), -2);
        } else {
          expect(eq.fin.mcap).toBeNull();
          expect(eq.fin.mcapCcy).toBeNull();
        }
      }
    }
  });

  it("TP-110 (CE-15-16): sealedGlobalCard Buffett moat bounds, iroic/ins/c13, zero -0.0% and zero 淨負債 US$ 0", () => {
    const next = lcg(1951610);
    // Exact CE-15-16 counterexample
    const ce = sealedGlobalCard("2330.TW", {
      nm: "台積電", mkt: "TW", ind: "晶圓代工",
      bf: { net_cash_usd: -0.3, ev_to_gp: 99999, roic: -0.0001, iroic: 0.35, owner_fcf_margin: -0.0001 },
      ins: [3, 1.5e6, 0],
      c13: ["Berkshire", "Coatue"],
    });
    assertLineMessages(ce);
    const ceTxt = toPlain(ce);
    expect(ceTxt).not.toContain("淨負債 US$ 0");
    expect(ceTxt).not.toContain("EV/毛利");
    expect(ceTxt).not.toContain("-0.0%");
    expect(ceTxt).toContain("增量ROIC 35.0%");
    expect(ceTxt).toContain("內部人非排程買進");
    expect(ceTxt).toContain("機構季末共識：Berkshire、Coatue");

    for (let i = 0; i < 200; i++) {
      const nc = i < 50 ? (next() - 0.5) * 0.98 : (next() - 0.5) * 3e15;
      const evGp = pick(next, [-5, 0, 12.4, 499.9, 500, 99999, NaN, Infinity]);
      const roic = pick(next, [-10, -5, -0.0001, 0.25, 49.9, 50, 80, NaN, Infinity]);
      const iroic = pick(next, [-6, -0.0001, 0.42, 55, NaN]);
      const owF = pick(next, [-120, -0.0001, 0.18, 120, Infinity]);
      const intCov = pick(next, [-2, 0, 8.5, 120, 1e4, Infinity]);
      const msgs = sealedGlobalCard(`S${i}.TW`, {
        nm: `測試${i}`, mkt: "TW", ind: "半導體", yoy: (next() - 0.5) * 2,
        bf: { net_cash_usd: nc, ev_to_gp: evGp, roic, iroic, owner_fcf_margin: owF, interest_coverage: intCov },
      });
      assertLineMessages(msgs);
      const txt = toPlain(msgs);
      expect(txt).not.toContain("淨負債 US$ 0");
      expect(txt).not.toMatch(/-0\.0%|-0%/);
      expect(txt).not.toMatch(/NaN|Infinity/);
      if (!Number.isFinite(evGp) || evGp <= 0 || evGp >= 500) {
        expect(txt).not.toContain("EV/毛利");
      }
      if (!Number.isFinite(roic) || roic <= -5 || roic >= 50) {
        expect(txt).not.toMatch(/(?<!增量)ROIC /);
      }
    }
  });

  it("TP-111 (CE-15-17): Stockholm 2026-2027 full-year DST market-hours matrix (CET & CEST)", async () => {
    const emptyKv = { get: async () => null };
    const env = { PUBLIC_CACHE: emptyKv, V342_GLOBAL_LIVE_ENABLED: "false" };
    // Representative weekdays & weekends across 2026-2027 covering CET, CEST, and both DST transition weeks
    const cases: [string, boolean][] = [
      // Winter CET (UTC+1): 09:00..17:29 CET == 08:00..16:29 UTC
      ["2026-01-14T07:30:00Z", true],  // 08:30 CET closed
      ["2026-01-14T08:05:00Z", false], // 09:05 CET open
      ["2026-01-14T16:25:00Z", false], // 17:25 CET open
      ["2026-01-14T16:35:00Z", true],  // 17:35 CET closed
      ["2026-01-14T23:30:00Z", true],  // 00:30 CET Thu midnight closed
      ["2026-02-18T11:00:00Z", false], // 12:00 CET open
      ["2026-03-27T07:30:00Z", true],  // Fri before spring DST: 08:30 CET closed
      ["2026-03-27T08:30:00Z", false], // Fri before spring DST: 09:30 CET open
      // Summer CEST (UTC+2): 09:00..17:29 CEST == 07:00..15:29 UTC
      ["2026-03-30T06:55:00Z", true],  // Mon after spring DST: 08:55 CEST closed
      ["2026-03-30T07:05:00Z", false], // Mon after spring DST: 09:05 CEST open
      ["2026-04-15T07:30:00Z", false], // 09:30 CEST open
      ["2026-05-20T15:25:00Z", false], // 17:25 CEST open
      ["2026-05-20T15:35:00Z", true],  // 17:35 CEST closed
      ["2026-06-17T07:30:00Z", false], // 09:30 CEST open
      ["2026-07-08T07:30:00Z", false], // Exact CE-15-17 counterexample! 09:30 CEST open
      ["2026-07-08T22:30:00Z", true],  // 00:30 CEST Thu midnight closed
      ["2026-08-12T10:00:00Z", false], // 12:00 CEST open
      ["2026-09-16T15:20:00Z", false], // 17:20 CEST open
      ["2026-10-23T07:30:00Z", false], // Fri before autumn DST: 09:30 CEST open
      // Back to Winter CET (2026-10-25 01:00Z)
      ["2026-10-26T07:30:00Z", true],  // Mon after autumn DST: 08:30 CET closed
      ["2026-10-26T08:30:00Z", false], // Mon after autumn DST: 09:30 CET open
      ["2026-11-18T12:00:00Z", false], // 13:00 CET open
      ["2026-12-26T10:00:00Z", true],  // Saturday closed
      ["2026-07-12T10:00:00Z", true],  // Summer Sunday closed
      // 2027 DST check (spring 2027-03-28, autumn 2027-10-31)
      ["2027-03-26T07:30:00Z", true],  // Fri before 2027 spring DST: 08:30 CET closed
      ["2027-03-29T07:30:00Z", false], // Mon after 2027 spring DST: 09:30 CEST open
      ["2027-07-14T07:30:00Z", false], // Summer 2027 open
      ["2027-10-29T07:30:00Z", false], // Fri before 2027 autumn DST: 09:30 CEST open
      ["2027-11-01T07:30:00Z", true],  // Mon after 2027 autumn DST: 08:30 CET closed
    ];

    for (const [iso, expectClosed] of cases) {
      vi.setSystemTime(Date.parse(iso));
      const msgs = await resolveGlobalOptionsLive(env, {
        typed: "ABB.ST",
        period: "monthly",
        explicit: true,
        label: "每月期權",
        isText: true,
      });
      const txt = toPlain(msgs);
      expect(txt.includes("斯德哥爾摩非盤中"), `timestamp ${iso} expectedClosed=${expectClosed}`).toBe(expectClosed);
    }
  });

  it("TP-112 (CE-15-18, CE-15-23, CE-15-30, N-04): TS options 3-tier bimono, sure(), limit<spot, WeakMap memo, cspBuffettGuard & topic re-rank", async () => {
    const next = lcg(1951612);
    const expMs = Date.UTC(2026, 11, 18); // 2026-12-18 (third Friday, ~26d from NOW)
    const expSec = Math.floor(expMs / 1000);

    // Part A: 50 randomized chains through liveOptionCycle (mO)
    for (let i = 0; i < 50; i++) {
      stubCaches();
      const spot = 50 + Math.round(next() * 250);
      const iv = 0.25 + next() * 0.45;
      const dte = Math.round((expMs - Date.UTC(2026, 10, 22)) / 864e5);
      const strikes = [1.01, 1.03, 1.05, 1.07, 1.09, 1.12, 1.15, 1.2, 1.25].map((m) => Number((spot * m).toFixed(2)));
      const calls: any[] = strikes.map((k, idx) => {
        // Inject wide-spread trap (fails sure()) on idx===2 and limit>=spot poison on idx===0 every other trial
        if (idx === 2 && i % 2 === 0) return { strike: k, bid: 0.2, ask: 18, impliedVolatility: iv, openInterest: 500, volume: 100, contractSize: "REGULAR" };
        if (idx === 0 && i % 3 === 0) return { strike: k, bid: spot + 1, ask: spot + 2, impliedVolatility: iv, openInterest: 500, volume: 100, contractSize: "REGULAR" };
        return makeCallLeg(spot, k, dte, iv);
      });
      // Also inject non-monotonic mispriced call leg trap
      calls.push({ strike: Number((spot * 1.11).toFixed(2)), bid: 0.06, ask: 0.08, impliedVolatility: 0.05, openInterest: 500, volume: 100, contractSize: "REGULAR" });

      const fetchFn = async (u: string) => {
        if (u.includes("fc.yahoo.com")) return new Response("", { status: 200, headers: { "set-cookie": "A1=ok; Path=/" } });
        if (u.includes("getcrumb")) return new Response("crumb12345", { status: 200 });
        if (u.includes("/v7/finance/options/")) {
          return new Response(JSON.stringify({
            optionChain: {
              result: [{
                quote: { currency: "USD", regularMarketPrice: spot, regularMarketTime: Math.floor(NOW / 1000) },
                expirationDates: [expSec],
                options: [{ expirationDate: expSec, calls, puts: [] }],
              }],
            },
          }), { status: 200 });
        }
        return new Response("{}", { status: 404 });
      };
      const cycle = await liveOptionCycle({ V342_GLOBAL_LIVE_ENABLED: "true" }, `OPT${i}`, "monthly", fetchFn);
      if (cycle && cycle.suggestions.length) {
        const hi = cycle.suggestions.find((s: any) => s.role === "HIGH_STRIKE");
        const bal = cycle.suggestions.find((s: any) => s.role === "BALANCED");
        const mid = cycle.middle_suggestion;
        for (const s of [...cycle.suggestions, ...(mid ? [mid] : [])]) {
          expect(s.delta).toBeGreaterThan(0);
          expect(s.delta).toBeLessThanOrEqual(0.4);
          expect(s.limit_price).toBeGreaterThan(0);
          expect(s.limit_price).toBeLessThan(spot);
          expect(s.limit_price).toBeGreaterThanOrEqual(s.bid - 1e-9);
          expect(s.strike).toBeGreaterThan(spot);
          // Must never pick wide-spread trap (bid=0.2, ask=18)
          expect(s.ask - s.bid).toBeLessThan(15);
        }
        if (hi && bal) {
          expect(bal.strike).toBeLessThan(hi.strike);
          expect(hi.limit_price).toBeLessThan(bal.limit_price);
        }
        if (hi && mid && bal) {
          expect(bal.strike).toBeLessThan(mid.strike);
          expect(mid.strike).toBeLessThan(hi.strike);
          expect(hi.limit_price).toBeLessThan(mid.limit_price);
          expect(mid.limit_price).toBeLessThan(bal.limit_price);
        }
      }
    }

    // Part B: loadOptionCycle rejects limit_price >= spot (bP upper bound guard)
    for (let i = 0; i < 30; i++) {
      const spot = 50 + i * 5;
      const badCycle = {
        schema: "v213-options-v2",
        generated_at: "2026-11-22T19:00:00Z",
        options: {
          BAD: {
            monthly: {
              ticker: "BAD", strategy: "COVERED_CALL", expiry: "2026-12-18", dte: 26, spot,
              currency: "USD", multiplier: 100, quote_basis: "delayed", timestamp: "2026-11-22T19:00:00Z",
              source: "test", provenance: "https://example.com/opt", rights_status: "operator_accepted_unlicensed",
              provider_id: "yahoo_finance_option_chain", jurisdiction: "US", venue: "US_LISTED_OPTIONS",
              instrument_kind: "equity_option", publication_scope: "public_line_quote",
              suggestions: [{
                role: "HIGH_STRIKE", strike: spot * 1.1, bid: spot, ask: spot + 1, limit_price: spot + i * 0.1,
                premium_per_contract: spot * 100, period_yield: 1, annualized_yield: 12, upside_to_strike: 0.1,
                delta: 0.2, delta_basis: "QUOTE_IMPLIED",
              }],
            },
          },
        },
      };
      const view = { integrity: "sealed", hasSealedObject: (k: string) => k === "v213:options:v2", json: async () => badCycle };
      const res = await loadOptionCycle(view, ["BAD"], "monthly", NOW);
      expect(res.status).toBe("QUOTE_INVALID_OR_STALE");
    }

    // Part C: buildCoveredCallMessages delta bounds, Phi(-d2), VRP, and z < 1 sigma warn
    const cycleBase: any = {
      ticker: "NVDA", strategy: "COVERED_CALL", expiry: "2026-12-18", dte: 26, spot: 100,
      currency: "USD", multiplier: 100, quote_basis: "delayed", timestamp: "2026-11-22T19:00:00Z",
      source: "Yahoo", provenance: "https://finance.yahoo.com/quote/NVDA/options",
      rights_status: "operator_accepted_unlicensed", provider_id: "yahoo_finance_option_chain",
      jurisdiction: "US", venue: "US_LISTED_OPTIONS", instrument_kind: "equity_option", publication_scope: "public_line_quote",
      historical_volatility: { hv20: 0.6, hv60: 0.55, source_url: "https://finance.yahoo.com/quote/NVDA", asof_date: "2026-11-22" },
      suggestions: [
        { role: "HIGH_STRIKE", strike: 112, bid: 1.0, ask: 1.1, limit_price: 1.05, premium_per_contract: 105, period_yield: 0.0105, annualized_yield: 0.147, upside_to_strike: 0.12, delta: 1.2, delta_basis: "QUOTE_IMPLIED" },
        { role: "BALANCED", strike: 103, bid: 2.8, ask: 3.0, limit_price: 2.9, premium_per_contract: 290, period_yield: 0.029, annualized_yield: 0.407, upside_to_strike: 0.03, delta: 0.35, iv: 0.35, delta_basis: "QUOTE_IMPLIED" },
      ],
    };
    const ccTxt = toPlain(buildCoveredCallMessages(cycleBase, "每月期權", { top20Rank: 1, arch: "HARDWARE_SUPPLY_BOTTLENECK" }));
    expect(ccTxt).not.toContain("保留持股近似勝率 -20%");
    expect(ccTxt).toContain("風險中立未穿價");
    expect(ccTxt).toContain("偏便宜");
    expect(ccTxt).toContain("平衡檔位於 1σ 內");

    // Part D: chooseIdeas WeakMap memo isolates distinct leg objects with identical strike:bid:ask but different delta
    for (let i = 0; i < 50; i++) {
      const k = 105 + i;
      const legBad = { strike: k, bid: 3.0, ask: 3.2, delta: 0.42 };
      const legGood = { strike: k, bid: 3.0, ask: 3.2, delta: 0.44 };
      const legSell = { strike: k + 8, bid: 1.1, ask: 1.2, delta: 0.25 };
      let calls = 0;
      const out = chooseIdeas([legBad, legGood, legSell], [], 100, 30, {
        liquid: (ls) => ls,
        sell: (l) => l.bid,
        buy: (l) => l.ask,
        sure: (l) => {
          calls++;
          return l.delta !== 0.42;
        },
      });
      // Must NOT reuse legBad's false result for legGood despite identical strike:bid:ask!
      expect(out.bull_call_spread.buy?.[4]).toBe(0.44);
      // Each distinct call leg checked at most once (WeakMap memo across buy_delta & sell_delta)
      expect(calls).toBeLessThanOrEqual(3);
    }

    // Part E: cspBuffettGuard strict positiveNum(netCash), non-string rf safety, macro tail risk
    for (let i = 0; i < 60; i++) {
      const nc = pick(next, [0, -1, -1e6, null, undefined, NaN]);
      const g1 = cspBuffettGuard({ intCov: 1.5, netCash: nc, rf: [null, 123, {}, "net_loss"] });
      expect(g1).not.toBeNull();
      expect(g1!).toContain("利息");
      expect(g1!).toContain("虧損");
      expect(cspBuffettGuard({ intCov: 1.5, netCash: 1e7 })).toBeNull();
      const gMac = cspBuffettGuard({ vixRatio: 1.05 });
      expect(gMac!).toContain("宏觀警示");
      const gHy = cspBuffettGuard({ hyOas: 4.5 });
      expect(gHy!).toContain("宏觀警示");
    }

    // Part F: buildBottleneckTopicMessages dynamic re-ranking preserves non-pending member set & priority order
    const allTopics = (bnkCatalog.topics as any[]).filter(
      (t) => Array.isArray(t.leaders) && t.leaders.filter((l: any) => !isPendingDealTarget(String(l[0]))).length >= 2,
    );
    for (let i = 0; i < 60; i++) {
      const baseTopic = pick(next, allTopics);
      const tid = String(baseTopic.id);
      const syms: string[] = baseTopic.leaders
        .map((l: any) => String(l[0]).toUpperCase())
        .filter((s: string) => !isPendingDealTarget(s));
      const topSym = pick(next, syms);
      const rdrSym = syms.find((s) => s !== topSym) ?? topSym;
      const vm = {
        generated_at: GENERATED,
        gt20: { asof: "2026-11-22", rows: [[1, topSym, "US", 0.6, "A", "T", null, "產業"]] },
        rdr: { asof: "2026-11-22", rows: [[1, rdrSym, "US", 1000, 0.4, 80, "S", "產業"]] },
        bnk: { asof: "2026-11-22", items: Object.fromEntries(syms.map((s, idx) => [s, [s === topSym ? "T" : s === rdrSym ? "R" : "P", s === topSym ? 1 : null, 50 + idx, 0.2, 0.4, "產業"]])) },
      };
      const txt = toPlain(buildBottleneckTopicMessages(tid, vm, true));
      for (const s of syms) expect(txt).toContain(s);
      if (topSym !== rdrSym) {
        expect(txt.indexOf(topSym)).toBeLessThan(txt.indexOf(rdrSym));
      }
    }
  });

  it("TP-113 (CE-15-19 / BLOCKER-01): t187ap04 cross-company Cache isolation & ROC slash date + 出表日期", async () => {
    const next = lcg(1951613);
    const ts = Array.from({ length: 30 }, (_, k) => Math.floor(NOW / 1000) - (30 - k) * 86400);
    const cl = ts.map((_, k) => 100 + k);

    for (let i = 0; i < 50; i++) {
      const cache = memCache();
      vi.stubGlobal("caches", { default: cache });
      let t187Hits = 0;
      const isOtc = i % 3 === 0;
      const sfx = isOtc ? "TWO" : "TW";
      const codeA = String(2300 + i);
      const codeB = String(3300 + i);
      const codeEmpty = String(9000 + i);
      const feed = [
        { 公司代號: codeA, 發言日期: "115/11/20", 主旨: `公司A專屬擴產公告${i}` },
        { 公司代號: codeB, 出表日期: "1151121", 主旨: `公司B專屬新廠公告${i}` },
      ];
      const fetchFn = async (u: string) => {
        if (u.includes("t187ap04")) {
          t187Hits++;
          return new Response(JSON.stringify(feed), { status: 200 });
        }
        if (u.includes("/v8/finance/chart/")) {
          return new Response(JSON.stringify({
            chart: { result: [{ meta: { currency: "TWD", regularMarketPrice: 130, shortName: "Co", regularMarketTime: ts.at(-1) }, timestamp: ts, indicators: { quote: [{ close: cl }], adjclose: [{ adjclose: cl }] } }] },
          }), { status: 200 });
        }
        return new Response("{}", { status: 404 });
      };

      // Randomize query order: critically includes empty-news stock queried FIRST!
      const order =
        i % 3 === 0
          ? [codeEmpty, codeA, codeB]
          : i % 3 === 1
            ? [codeA, codeEmpty, codeB]
            : [codeB, codeA, codeEmpty];
      const results = new Map<string, any>();
      for (const c of order) {
        const eq = await fetchLiveGlobalEquity({ V342_GLOBAL_LIVE_ENABLED: "true" }, `${c}.${sfx}`, fetchFn, true);
        results.set(c, eq?.news ?? []);
      }

      // Endpoint fetched ONCE and served from shared caches.default for the other 2 companies
      expect(t187Hits).toBe(1);
      // Zero cross-company bleed and zero silent wipeout!
      const newsA = results.get(codeA)!;
      const newsB = results.get(codeB)!;
      const newsEmpty = results.get(codeEmpty)!;
      expect(newsA.some((n: any) => n.t.includes(`公司A專屬擴產公告${i}`) && n.d === "2026-11-20")).toBe(true);
      expect(newsA.some((n: any) => n.t.includes(`公司B專屬`))).toBe(false);
      expect(newsB.some((n: any) => n.t.includes(`公司B專屬新廠公告${i}`) && n.d === "2026-11-21")).toBe(true);
      expect(newsB.some((n: any) => n.t.includes(`公司A專屬`))).toBe(false);
      expect(newsEmpty.some((n: any) => n.t.includes("專屬"))).toBe(false);
      // Consume rng to keep sequence advancing cleanly
      void next();
    }
  });

  it("TP-114 (CE-15-20 / BLOCKER-02): sealed hv_cycle 8-tuple -> hvBandLines & op.hv -> hvSeed end-to-end", async () => {
    const next = lcg(1951614);
    const asOf = "2026-11-22";

    // Part A: 50 randomized 8-tuple hv_cycle sealed deep records -> hvBandLines accuracy (< 1% error, zero 700%/3000% bug)
    for (let i = 0; i < 50; i++) {
      clearSealMemo();
      const sym = `72${String(i).padStart(2, "0")}.T`;
      const days = i % 2 === 0 ? 7 : 30;
      const hvPct = Number((15 + next() * 110).toFixed(1));
      const spot = Number((200 + next() * 4800).toFixed(2));
      const sD = (hvPct / 100) * Math.sqrt(days / 365);
      const loD = Number((spot * Math.exp(-sD)).toFixed(2));
      const hiD = Number((spot * Math.exp(sD)).toFixed(2));
      const deepDoc = {
        schema: "V351_COMPANY_DEEP_VIEW_MODEL_V1",
        as_of: asOf,
        cards: {
          [sym]: {
            nm: `日企${i}`,
            mkt: "JP",
            op: { v: ["hv", days, hvPct, spot, "JPY", loD, hiD, "D"] },
          },
        },
      };
      const store = await buildSealedWithOptional({ "v213:vm:company-deep:v1": deepDoc });
      const env = { PUBLIC_CACHE: kvOf(store), V342_GLOBAL_LIVE_ENABLED: "false" };
      const msgs = await resolveGlobalOptionsLive(env, {
        typed: sym, period: "monthly", explicit: true, label: "每月期權", isText: true,
      });
      const txt = toPlain(msgs);
      expect(txt).not.toContain("700.0%");
      expect(txt).not.toContain("3000.0%");
      expect(txt).not.toContain("波動率體制");

      const m = /±1\.5σ(?:\([^)]*\))?\s+([0-9,.]+)[～~]([0-9,.]+)/.exec(txt);
      expect(m, `missing ±1.5σ in ${txt}`).not.toBeNull();
      const loShown = Number(m![1]!.replace(/,/g, ""));
      const hiShown = Number(m![2]!.replace(/,/g, ""));
      const s30 = (hvPct / 100) * Math.sqrt(30 / 365);
      const expLo = spot * Math.exp(-1.5 * s30);
      const expHi = spot * Math.exp(1.5 * s30);
      expect(Math.abs(loShown - expLo) / expLo).toBeLessThan(0.01);
      expect(Math.abs(hiShown - expHi) / expHi).toBeLessThan(0.01);
    }

    // Part B: 25 randomized US stocks with sealed op.hv = [hv20, hv60, asof] -> hvSeed injects real HV20/HV60 into liveOptionCycle
    const expMs = Date.UTC(2026, 11, 18);
    const expSec = Math.floor(expMs / 1000);
    for (let i = 0; i < 25; i++) {
      clearSealMemo();
      stubCaches();
      const sym = `HVS${i}`;
      const spot = 100 + i * 2;
      const hv20 = Number((0.2 + next() * 0.4).toFixed(3));
      const hv60 = Number((0.2 + next() * 0.4).toFixed(3));
      const deepDoc = {
        schema: "V351_COMPANY_DEEP_VIEW_MODEL_V1",
        as_of: asOf,
        cards: {
          [sym]: {
            nm: `美股${i}`,
            mkt: "US",
            op: {
              v: ["hv", 30, hv60 * 100, spot, "USD", spot * 0.85, spot * 1.15, "D"],
              hv: [hv20, hv60, asOf],
            },
          },
        },
      };
      const store = await buildSealedWithOptional({ "v213:vm:company-deep:v1": deepDoc });
      const calls = [1.04, 1.07, 1.1, 1.14, 1.18].map((m) => makeCallLeg(spot, Number((spot * m).toFixed(2)), 26, 0.38));
      const fetchFn = async (u: string) => {
        if (u.includes("fc.yahoo.com")) return new Response("", { status: 200, headers: { "set-cookie": "A1=ok; Path=/" } });
        if (u.includes("getcrumb")) return new Response("crumb12345", { status: 200 });
        if (u.includes("/v7/finance/options/")) {
          return new Response(JSON.stringify({
            optionChain: {
              result: [{
                quote: { currency: "USD", regularMarketPrice: spot, regularMarketTime: Math.floor(NOW / 1000) },
                expirationDates: [expSec],
                options: [{ expirationDate: expSec, calls, puts: [] }],
              }],
            },
          }), { status: 200 });
        }
        return new Response("{}", { status: 404 });
      };
      const env = { PUBLIC_CACHE: kvOf(store), V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetchFn };
      const msgs = await resolveGlobalOptionsLive(env, {
        typed: sym, period: "monthly", explicit: true, label: "每月期權", isText: true,
      }, fetchFn);
      const txt = toPlain(msgs);
      expect(txt).toContain("IV/HV20");
    }
  });

  it("TP-115 (CE-15-21 / BLOCKER-03 & CE-4b): cleanDeep bf/iroic/ins/c13 passthrough & v342MacroLineAnswer full fr+eu e2e", async () => {
    const next = lcg(1951615);
    const asOf = "2026-11-22";

    // Part A: 100 randomized deep records through parseV351CompanyDeepFor -> cleanDeep -> sealedGlobalCard
    for (let i = 0; i < 100; i++) {
      const sym = `DP${i}`;
      const validBf = {
        roic: Number((0.05 + next() * 0.5).toFixed(3)),
        iroic: Number((0.1 + next() * 0.6).toFixed(3)),
        owner_fcf_margin: Number((-0.1 + next() * 0.4).toFixed(3)),
        net_cash_usd: Math.round((next() - 0.3) * 1e10),
        ev_to_gp: Number((5 + next() * 25).toFixed(2)),
        interest_coverage: Number((2 + next() * 40).toFixed(1)),
      };
      const goodDeep = parseV351CompanyDeepFor(
        {
          schema: "V351_COMPANY_DEEP_VIEW_MODEL_V1",
          as_of: asOf,
          cards: {
            [sym]: {
              nm: `深度${i}`,
              mkt: "US",
              bf: validBf,
              ins: [2, 2_500_000, 0],
              c13: ["FundAlpha", "FundBeta"],
              op: { hv: [0.32, 0.28, asOf] },
            },
          },
        },
        sym,
        NOW,
      );
      expect(goodDeep).not.toBeNull();
      expect(goodDeep.bf).toEqual(validBf);
      expect(goodDeep.ins).toEqual([2, 2_500_000, 0]);
      expect(goodDeep.c13).toEqual(["FundAlpha", "FundBeta"]);
      expect(goodDeep.op.hv).toEqual([0.32, 0.28, asOf]);

      const card = sealedGlobalCard(sym, goodDeep);
      assertLineMessages(card);
      const cardTxt = toPlain(card);
      expect(cardTxt).toContain("巴菲特護城河");
      expect(cardTxt).toContain("增量ROIC");
      expect(cardTxt).toContain("內部人非排程買進");
      expect(cardTxt).toContain("機構季末共識");

      // Corrupted bf (non-finite or unknown key) must be fail-closed stripped without wiping sibling fields
      const badBf = i % 2 === 0 ? { roic: NaN } : { roic: 0.2, evil_key: 1 };
      const stripped = parseV351CompanyDeepFor(
        {
          schema: "V351_COMPANY_DEEP_VIEW_MODEL_V1",
          as_of: asOf,
          cards: { [sym]: { nm: `深度${i}`, mkt: "US", bf: badBf } },
        },
        sym,
        NOW,
      );
      expect(stripped).not.toBeNull();
      expect(stripped.nm).toBe(`深度${i}`);
      expect(stripped.bf).toBeUndefined();
    }

    // Part B: 25 randomized macro documents with full fr + eu through v342MacroLineAnswer + options optCtx propagation
    const vms = await viewModels();
    for (let i = 0; i < 25; i++) {
      clearSealMemo();
      const vixR = Number((0.85 + next() * 0.35).toFixed(3));
      const hyOas = Number((2.8 + next() * 3.5).toFixed(2));
      const dfii10 = Number((-0.002 + next() * 2.5).toFixed(4));
      const netLiq = Number((5200 + next() * 1200).toFixed(1));
      const netLiq4w = Number((-3 + next() * 6).toFixed(2));
      const euInd = Number((-4 + next() * 10).toFixed(1));
      const euPpi = Number((-2 + next() * 8).toFixed(1));

      const macroDoc = {
        title: "TOP5產業總覽",
        generated_at: GENERATED,
        horizon: "12-36M",
        data_basis: { as_of: asOf },
        industries: Array.from({ length: 5 }, (_, k) => makeMacroCard(k + 1)),
        fr: {
          hy_oas: hyOas,
          hy_date: "2026-11-20",
          semi_ip_yoy: 12.5,
          semi_ip_date: "2026-10-01",
          vix_ratio: vixR,
          dfii10,
          net_liquidity_b: netLiq,
          net_liq_4w_pct: netLiq4w,
        },
        eu: {
          ea_ind_prod: { period: "2026-09", yoy_pct: euInd },
          ea_ppi_yoy: { period: "2026-09", value: euPpi },
        },
      };
      const store = await buildSealedWithOptional(vms, macroDoc);
      const env = { PUBLIC_CACHE: kvOf(store), V342_GLOBAL_LIVE_ENABLED: "false" };
      const flexAns = await v342MacroLineAnswer(env, parseQuery("宏觀產業分析"));
      expect(Array.isArray(flexAns)).toBe(true);
      assertLineMessages(flexAns);
      const txt = toPlain(flexAns);
      expect(txt).toContain("VIX/3M");
      expect(txt).toContain("10Y實質利率");
      expect(txt).toContain("Fed淨流動性");
      expect(txt).toContain("歐元區工業生產 YoY");
      expect(txt).toContain("歐元區 PPI YoY");
      expect(txt).not.toMatch(/-0\.00%|-0\.0%/);
    }
  });

  it("TP-116 (CE-15-30 / MAJOR-08 & CE-TS-4c/4d): ADR <=5 msgs without truncation & v342-line gate before PUBLIC_CACHE.get + lookup_failed fail-closed", async () => {
    const next = lcg(1951616);
    const asOf = "2026-11-22";
    const futureMonth = "202703";

    // Part A: ADR monthly & weekly->monthly fallback (BOTH explicit:false AND explicit:true) with TAIFEX EOD + live parity + 2-carousel monthly ideas
    const adrCases: [string, string, number, boolean, "weekly" | "monthly"][] = [
      ["2330.TW", "TSM", 5, false, "weekly"],
      ["2330.TW", "TSM", 5, true, "monthly"],
      ["2330.TW", "TSM", 5, true, "weekly"], // explicit weekly->monthly fallback with adrEq + TAIFEX EOD!
      ["ASML.AS", "ASML", 1, false, "weekly"],
      ["ASML.AS", "ASML", 1, true, "monthly"],
      ["ASML.AS", "ASML", 1, true, "weekly"],
      ["9988.HK", "BABA", 8, true, "monthly"],
      ["9988.HK", "BABA", 8, true, "weekly"],
    ];

    for (let idx = 0; idx < adrCases.length; idx++) {
      const [localSym, adrSym, ratio, explicit, period] = adrCases[idx]!;
      expect((adrMap.listings as any)[localSym]?.adr).toBe(adrSym);
      clearSealMemo();
      stubCaches();
      const spot = 180 + idx * 5;
      const dte = 26;
      const hiC = makeCallLeg(spot, spot * 1.12, dte, 0.38);
      const balC = makeCallLeg(spot, spot * 1.05, dte, 0.38);
      const pLeg = makePutLeg(spot, spot * 0.9, dte, 0.38);
      const optDoc = {
        schema: "v213-options-v2",
        generated_at: "2026-11-22T19:00:00Z",
        options: {
          [adrSym]: {
            weekly: { unavailable: "本週無可用週選" },
            monthly: {
              ticker: adrSym, strategy: "COVERED_CALL", expiry: "2026-12-18", dte, spot,
              currency: "USD", multiplier: 100, quote_basis: "delayed", timestamp: "2026-11-22T19:00:00Z",
              source: "Yahoo", provenance: `https://finance.yahoo.com/quote/${adrSym}/options`,
              rights_status: "operator_accepted_unlicensed", provider_id: "yahoo_finance_option_chain",
              jurisdiction: "US", venue: "US_LISTED_OPTIONS", instrument_kind: "equity_option",
              publication_scope: "public_line_quote",
              suggestions: [
                { role: "HIGH_STRIKE", strike: hiC.strike, bid: hiC.bid, ask: hiC.ask, limit_price: hiC.bid, premium_per_contract: hiC.bid * 100, period_yield: hiC.bid / spot, annualized_yield: (hiC.bid / spot) * 14, upside_to_strike: hiC.strike / spot - 1, delta: 0.18, delta_basis: "QUOTE_IMPLIED" },
                { role: "BALANCED", strike: balC.strike, bid: balC.bid, ask: balC.ask, limit_price: balC.bid, premium_per_contract: balC.bid * 100, period_yield: balC.bid / spot, annualized_yield: (balC.bid / spot) * 14, upside_to_strike: balC.strike / spot - 1, delta: 0.32, delta_basis: "QUOTE_IMPLIED" },
              ],
              strategies: {
                // Include valid protective_put so buildCoveredCallMessages emits 2 Flex carousels (worst-case message count!)
                protective_put: { put: [pLeg.strike, pLeg.bid, pLeg.ask, pLeg.ask, 0.25] },
              },
            },
          },
        },
      };
      const taifexDoc = {
        schema: "v213-taifex-eod-v1",
        trade_date: asOf,
        symbols: {
          "2330.TW": {
            contract: "CDO",
            expiries: [{ e: futureMonth, oi: [2000, 1500], c: [[1100, 18.5, 1200, 300]], p: [[950, 9.2, 900, 200]] }],
          },
        },
      };
      const store = await buildSealedWithOptional({
        "v213:options:v2": optDoc,
        "v213:taifex-eod:v1": taifexDoc,
      });
      const localCcy = localSym.endsWith(".TW") ? "TWD" : localSym.endsWith(".AS") ? "EUR" : "HKD";
      const localPx = localSym.endsWith(".TW") ? 1100 : localSym.endsWith(".AS") ? 170 : 180;
      const fxRate = localSym.endsWith(".TW") ? 32 : localSym.endsWith(".AS") ? 0.92 : 7.8;
      const parityFetch = async (u: string) => {
        if (u.includes("frankfurter.dev")) return new Response(JSON.stringify({ rates: { [localCcy]: fxRate } }), { status: 200 });
        if (u.includes(encodeURIComponent(localSym))) {
          return new Response(JSON.stringify({ chart: { result: [{ meta: { regularMarketPrice: localPx, currency: localCcy } }] } }), { status: 200 });
        }
        if (u.includes(encodeURIComponent(adrSym)) && u.includes("/v8/finance/chart/")) {
          return new Response(JSON.stringify({ chart: { result: [{ meta: { regularMarketPrice: spot, currency: "USD" } }] } }), { status: 200 });
        }
        return new Response("{}", { status: 404 });
      };
      const env = { PUBLIC_CACHE: kvOf(store), V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: parityFetch };
      const msgs = await resolveGlobalOptionsLive(
        env,
        { typed: localSym, period, explicit, label: period === "monthly" ? "每月期權" : "每週期權", isText: false },
        parityFetch,
      );
      expect(msgs.length).toBeLessThanOrEqual(5);
      // Every single element MUST be a valid LINE message object (never raw strings!)
      assertLineMessages(msgs);
      const txt = toPlain(msgs);
      expect(txt).not.toContain("【undefined】");
      expect(txt).toContain(adrSym);
      expect(txt).toContain(`1 ADR＝${ratio}`);
      expect(txt).toContain("保護性賣權");
      if (localSym === "2330.TW") {
        expect(txt).toContain("EOD");
        expect(txt).toContain("CDO");
      }
    }

    // Part B: v342-line.ts gate BEFORE PUBLIC_CACHE.get & lookup_failed fail-closed
    const worker = { fetch: handleV342Line };
    for (let i = 0; i < 15; i++) {
      clearSealMemo();
      const world = await lineWorld();
      const pubSpy = vi.spyOn(world.pub, "get");
      const evId = `dup-ev-${i}-${Math.floor(next() * 1e6)}`;

      // First valid request passes gate and reads snapshot
      const r1 = await world.post(worker, FRIEND, "Top20", "valid", evId);
      expect(r1.status).toBe(200);
      expect(r1.messages).not.toBeNull();

      // Replayed duplicate event MUST be stopped by gate with ZERO PUBLIC_CACHE.get calls!
      pubSpy.mockClear();
      const r2 = await world.post(worker, FRIEND, "Top20", "valid", evId);
      expect(r2.status).toBe(200);
      expect(r2.messages).toBeNull();
      expect(pubSpy).toHaveBeenCalledTimes(0);
    }

    // lookup_failed fail-closed: TENANT_PRIVATE_CACHE.get throws -> OWNER_ONLY & delete_data must NOT call gateAdmit or PUBLIC_CACHE.get!
    const failCommands = ["取消配對", "通知狀態", "刪除我的資料", "配對 TESTCODE12345"];
    for (let i = 0; i < 20; i++) {
      clearSealMemo();
      const cmd = failCommands[i % failCommands.length]!;
      const world = await lineWorld();
      const pubSpy = vi.spyOn(world.pub, "get");
      const gateSpy = vi.spyOn(world.gate, "get");
      vi.spyOn(world.priv, "get").mockRejectedValue(new Error("KV_TRANSIENT_FAILURE"));

      const res = await world.post(worker, FRIEND, cmd, "valid", `lf-ev-${i}`);
      expect(res.status).toBe(200);
      expect(gateSpy).toHaveBeenCalledTimes(0);
      expect(pubSpy).toHaveBeenCalledTimes(0);
      if (cmd !== "配對 TESTCODE12345") {
        expect(res.text).toContain("服務目前忙碌");
        expect(res.text).not.toContain("僅限服務擁有者");
      }
    }
  });
});
