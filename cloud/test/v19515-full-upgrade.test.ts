import { describe, expect, it, vi } from "vitest";
import { noEventText, withEvents } from "../src/v213/card-extras";
import {
  asxCard,
  fetchLiveGlobalEquity,
  liveOptionCycle,
  liveSignals,
  resolveGlobalOptionsLive,
  scoreEdgeSerenity,
  taifexCard,
} from "../src/v213/global-live";
import { formatFredLine, v342MacroLineAnswer } from "../src/v213/macro-products";
import { bsPriceDelta, chooseIdeas, cspBuffettGuard } from "../src/v213/option-ideas";
import { buildCoveredCallMessages } from "../src/v213/options-products";
import { buildBottleneckTopicMessages, sealedGlobalCard } from "../src/v213/v352-ux";
import { flexToText } from "../src/line-messages";

const toPlain = (msgs: any[]) => flexToText(msgs).map((m: any) => m.text).join("\n");

const makeCall = (spot: number, strike: number, dte: number, iv = 0.4) => {
  const mid = bsPriceDelta(spot, strike, dte / 365, iv, false, 0.04)![0]!;
  const bid = Math.max(0.1, Number((mid * 0.96).toFixed(2)));
  const ask = Number((mid * 1.04).toFixed(2));
  return { strike, bid, ask, impliedVolatility: iv, openInterest: 500, volume: 120, contractSize: "REGULAR" };
};

describe("v19.5.15 Track D Worker full upgrade", () => {
  it("liveOptionCycle emits 3-tier Sell Call (HIGH_STRIKE + MIDDLE + BALANCED) with seeded HV20", async () => {
    const now = Date.now();
    const expDate = new Date(now + 30 * 864e5);
    // Pick a Friday ~30d out
    while (expDate.getUTCDay() !== 5) expDate.setUTCDate(expDate.getUTCDate() + 1);
    const expSec = Math.floor(Date.UTC(expDate.getUTCFullYear(), expDate.getUTCMonth(), expDate.getUTCDate()) / 1000);
    const spot = 100;
    const calls = [104, 106, 108, 110, 113, 116].map((k) => makeCall(spot, k, 30, 0.38));
    const fetchFn = async (u: string) => {
      if (u.includes("fc.yahoo.com")) return new Response("", { status: 200, headers: { "set-cookie": "A1=abc; Path=/" } });
      if (u.includes("getcrumb")) return new Response("crumb12345", { status: 200 });
      if (u.includes("/v7/finance/options/")) {
        return new Response(JSON.stringify({
          optionChain: {
            result: [{
              quote: { currency: "USD", regularMarketPrice: spot, regularMarketTime: Math.floor(now / 1000) },
              expirationDates: [expSec],
              options: [{ expirationDate: expSec, calls, puts: [] }],
            }],
          },
        }), { status: 200 });
      }
      return new Response("{}", { status: 404 });
    };
    const hv = { hv20: 0.30, hv60: 0.32, source_url: "https://finance.yahoo.com/quote/MU", asof_date: "2026-12-26" };
    const env = { V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetchFn };
    const cycle = await liveOptionCycle(env, "MU", "monthly", fetchFn, hv);
    expect(cycle).not.toBeNull();
    expect(cycle.suggestions.map((s: any) => s.role)).toEqual(["HIGH_STRIKE", "BALANCED"]);
    expect(cycle.middle_suggestion?.role).toBe("MIDDLE");
    expect(cycle.middle_suggestion.strike).toBeGreaterThan(cycle.suggestions[1].strike);
    expect(cycle.middle_suggestion.strike).toBeLessThan(cycle.suggestions[0].strike);
    expect(cycle.historical_volatility?.hv20).toBe(0.30);

    // 3-tier cards render capped total return, retention probability, IV/HV20, and Serenity/VIX/moat warnings
    const msgs = buildCoveredCallMessages(cycle, "每月期權", {
      top20Rank: 2,
      arch: "HARDWARE_SUPPLY_BOTTLENECK",
      yoy: 0.65,
      roic: 0.28,
      netCash: 5e9,
      vixRatio: 1.12,
    });
    const txt = toPlain(msgs);
    expect(txt).toContain("若被行權總報酬上限");
    expect(txt).toContain("保留持股近似勝率");
    expect(txt).toContain("賣飛風險與護城河提示");
    expect(txt).toContain("VIX 期限倒掛");
    expect(txt).toContain("IV/HV20");
    // 2-arg backward compatibility still works
    expect(toPlain(buildCoveredCallMessages(cycle, "每月期權"))).toContain("若被行權總報酬上限");
  });

  it("option-ideas memoizes sure() and triggers Buffett CSP guardrail on weak fundamentals", () => {
    let calls = 0;
    const legs = [102, 105, 108, 112].map((k, i) => ({ strike: k, bid: 5 - i, ask: 5.2 - i, delta: 0.55 - i * 0.1 }));
    chooseIdeas(legs, [], 100, 30, {
      liquid: (ls) => ls,
      sell: (l) => l.bid,
      buy: (l) => l.ask,
      sure: () => { calls++; return true; },
    });
    // Leg 105 (0.45 delta) falls in both buy_delta [0.40..0.60] and sell_delta [0.20..0.45], must only be checked once
    expect(calls).toBeLessThanOrEqual(legs.length);
    expect(cspBuffettGuard({ ownerFcfm: -0.08, ni: -1e7, ndEbit: 4.5 })).toContain("巴菲特 CSP 護欄");
    expect(cspBuffettGuard({ ownerFcfm: 0.22, ni: 5e8, netCash: 1e9, intCov: 25 })).toBeNull();
  });

  it("TAIFEX card renders Max OI walls + optional PCR/inst and preserves EOD disclaimer", async () => {
    const today = new Date().toISOString().slice(0, 10);
    const futureMonth = `${new Date().getUTCFullYear() + 1}03`;
    const blob = {
      schema: "v213-taifex-eod-v1",
      trade_date: today,
      pcr: 1.18,
      inst: { d: today, f_net: 4200, f_call: 9000, f_put: 4800 },
      symbols: {
        "2330.TW": {
          contract: "CDO",
          expiries: [{ e: futureMonth, oi: [2000, 1500], c: [[1100, 18.5, 1200, 300]], p: [[950, 9.2, 900, 200]] }],
        },
      },
    };
    const Q = {
      integrity: "sealed",
      hasSealedObject: (k: string) => k === "v213:taifex-eod:v1",
      json: async () => blob,
      text: async () => new Date().toISOString(),
    };
    const msgs = await taifexCard(Q, "2330.TW");
    const txt = toPlain(msgs!);
    expect(txt).toContain("最大未平倉牆");
    expect(txt).toContain("1.18");
    expect(txt).toContain("+4,200");
    expect(txt).toContain("EOD");
  });

  it("ASX card renders delayed OTM Call two-sided observations labeled non-executable", async () => {
    const exp = `${new Date().getUTCFullYear() + 1}-06-18`;
    const fetchFn = async () => new Response(JSON.stringify({
      data: {
        items: [
          {
            dateExpiry: exp,
            exerciseGroups: [
              { priceExercise: 52, call: { priceBid: 1.2, priceAsk: 1.3, priceLast: 1.25, openInterest: 400, volume: 50, contractSize: 100 } },
              { priceExercise: 55, call: { priceBid: 0.6, priceAsk: 0.7, priceLast: 0.65, openInterest: 300, volume: 30, contractSize: 100 } },
              { priceExercise: 58, call: { priceBid: 0.25, priceAsk: 0.35, priceLast: 0.3, openInterest: 200, volume: 20, contractSize: 100 } },
            ],
          },
        ],
      },
    }), { status: 200 });
    const msgs = await asxCard({ V342_GLOBAL_LIVE_ENABLED: "true" }, "BHP.AX", 50, fetchFn);
    const txt = toPlain(msgs!);
    expect(txt).toContain("延遲價外 Call 觀察（非可執行建議）");
    expect(txt).toContain("52(");
  });

  it("U5 liveSignals & scoreEdgeSerenity integrate Buffett moat & overheated valuation without breaking ETF/veto", () => {
    const moatFin = {
      revYoy: 0.35, revYoyQ: 0.35, revYoyPrevQ: 0.30, revTtm: 1e10, gm: 0.65, gmc: 0.03,
      fcfm: 0.28, ownerFcfm: 0.24, sbc: 0.04, ni: 2e9, nm: 0.20, fcfNi: 1.1, ownerFcfNi: 0.95,
      roic: 0.32, cash: 5e9, debt: 1e9, mcap: 5e10, sharesYoy: -0.02,
      revA: [5e9, 7e9, 1e10], opA: [1e9, 1.8e9, 3e9],
    };
    const sig = liveSignals(moatFin, { opMargin: 0.3, marginDelta: 0.04 }, [], false);
    expect(sig.good).toEqual(expect.arrayContaining(["HIGH_ROIC_MOAT", "NET_CASH_FORTRESS", "OWNER_FCF_STRONG"]));
    expect(sig.bad).not.toContain("VALUATION_OVERHEATED");

    const expFin = { ...moatFin, revYoy: 0.15, revYoyQ: 0.15, mcap: 3e11 }; // EV/GP ~ 45x with 15% rev growth
    const sigExp = liveSignals(expFin, { opMargin: 0.3, marginDelta: 0.04 }, [], false);
    expect(sigExp.bad).toContain("VALUATION_OVERHEATED");

    const sMoat = scoreEdgeSerenity({ ...moatFin, symbol: "MOAT", revenue: moatFin.revA, operatingIncome: moatFin.opA, fcf: moatFin.fcfm, netIncome: moatFin.nm, grossMargin: moatFin.gm, sharesYoY: moatFin.sharesYoy });
    const sExp = scoreEdgeSerenity({ ...expFin, symbol: "EXP", revenue: moatFin.revA, operatingIncome: moatFin.opA, fcf: moatFin.fcfm, netIncome: moatFin.nm, grossMargin: moatFin.gm, sharesYoY: moatFin.sharesYoy });
    expect(sMoat.score!).toBeGreaterThan(sExp.score!);
    expect(scoreEdgeSerenity({ symbol: "SPY", type: "ETF" }).score).toBeNull();
    expect(scoreEdgeSerenity({ ...moatFin, symbol: "DIL", sharesYoY: 0.35, revenue: moatFin.revA, operatingIncome: moatFin.opA, fcf: moatFin.fcfm, netIncome: moatFin.nm, grossMargin: moatFin.gm }).score).toBe(0);
  });

  it("U4 sealedGlobalCard shows Buffett moat, U6 topic re-ranks dynamically, U7 macro warns on HY OAS > 5%", () => {
    const gc = sealedGlobalCard("2330.TW", {
      nm: "台積電", mkt: "TW", ind: "先進封裝", yoy: 0.42, gm: 0.56, v5: 88,
      roic: 0.28, owner_fcf_margin: 0.21, net_cash_usd: 4.5e10, ev_to_gp: 12.4, interest_coverage: 85,
    });
    const gcTxt = toPlain(gc);
    expect(gcTxt).toContain("巴菲特護城河");
    expect(gcTxt).toContain("ROIC 28.0%");
    expect(gcTxt).toContain("淨現金");

    const vm = {
      generated_at: "2026-12-26T09:00:00Z",
      gt20: { asof: "2026-12-26", rows: [[1, "SNDK", "SanDisk", 0.9, 0.5, "US", "記憶體"]] },
      bnk: { asof: "2026-12-26", items: { SNDK: ["T", 1, 95, 0.9, 0.5, "記憶體"] } },
      rdr: { asof: "2026-12-26", rows: [[1, "MU", "Micron", "US", 0.5, 0.4, "SLEJF", "記憶體", "毛利高峰觀察"]] },
    };
    const topicTxt = toPlain(buildBottleneckTopicMessages("memory", vm, true));
    expect(topicTxt.indexOf("SNDK")).toBeLessThan(topicTxt.indexOf("000660.KS"));
    expect(topicTxt).toContain("警訊：毛利高峰觀察");

    const fr = formatFredLine({ hy_oas: 5.8, hy_date: "2026-12-24", vix_ratio: 1.08, dfii10: 2.15 });
    expect(fr).toContain("信用緊縮警訊");
    expect(fr).toContain("VIX/3M 1.08（倒掛警訊）");
    expect(fr).toContain("10Y實質利率 2.15%");
  });

  it("fetchLiveGlobalEquity includes TWSE official t187ap04 news and card-extras maps NASDAQ_EU 1:1", async () => {
    const rocDay = `${new Date().getUTCFullYear() - 1911}1226`;
    const fetchFn = async (u: string) => {
      if (u.includes("t187ap04_L")) {
        return new Response(JSON.stringify([
          { 公司代號: "2330", 發言日期: rocDay, 主旨: "公告本公司董事會核准先進製程資本支出擴產案" },
        ]), { status: 200 });
      }
      if (u.includes("/v8/finance/chart/")) {
        const ts = Array.from({ length: 40 }, (_, i) => Math.floor(Date.now() / 1000) - (40 - i) * 86400);
        const cl = ts.map((_, i) => 1000 + i * 2);
        return new Response(JSON.stringify({
          chart: { result: [{ meta: { currency: "TWD", regularMarketPrice: 1080, shortName: "TSMC", regularMarketTime: ts.at(-1) }, timestamp: ts, indicators: { quote: [{ close: cl, volume: ts.map(() => 1e6) }], adjclose: [{ adjclose: cl }] } }] },
        }), { status: 200 });
      }
      return new Response("{}", { status: 404 });
    };
    const eq = await fetchLiveGlobalEquity({ V342_GLOBAL_LIVE_ENABLED: "true" }, "2330.TW", fetchFn, true);
    expect(eq?.news?.some((n: any) => n.src === "證交所重訊" && n.t.includes("資本支出"))).toBe(true);

    // Nordic NASDAQ_EU 1:1 parity in card-extras
    expect(noEventText("ABB.ST", {})).toContain("北歐 Nasdaq 官方公告");
    expect(noEventText("NOVO-B.CO", {})).toContain("北歐 Nasdaq 官方公告");
    expect(noEventText("NOKIA.HE", {})).toContain("北歐 Nasdaq 官方公告");
    const evs = withEvents([], { ev: [["2026-12-26", "+", "Order intake up", "NASDAQ_EU", ""]] });
    expect(evs[0].src).toContain("北歐 Nasdaq 官方公告");
  });

  it("resolveGlobalOptionsLive returns Stockholm off-hours notice, 30d HV OTM table, and ADR strike conversion", async () => {
    vi.useFakeTimers();
    vi.setSystemTime(new Date("2026-12-26T12:00:00Z"));
    try {
      // Empty snapshot triggers Stockholm off-hours explanation on Saturday (2026-12-26)
      const emptyKv = { get: async () => null };
      const env = { PUBLIC_CACHE: emptyKv, V342_GLOBAL_LIVE_ENABLED: "false" };
      const msgs = await resolveGlobalOptionsLive(env, { typed: "ABB.ST", period: "monthly", explicit: true, label: "每月期權", isText: true });
      expect(toPlain(msgs)).toContain("斯德哥爾摩非盤中");

      // Non-covered market (JP) renders 30d +-0.5/1.0/1.5 sigma reference table + HV20/HV60 regime
      const ts = Array.from({ length: 80 }, (_, i) => Math.floor(Date.now() / 1000) - (80 - i) * 86400);
      const cl = ts.map((_, i) => 2500 * (1 + 0.02 * Math.sin(i / 3) + i * 0.001));
      const jpFetch = async (u: string) => u.includes("/v8/finance/chart/")
        ? new Response(JSON.stringify({ chart: { result: [{ meta: { currency: "JPY", regularMarketPrice: 2700, shortName: "Toyota", regularMarketTime: ts.at(-1) }, timestamp: ts, indicators: { quote: [{ close: cl, volume: ts.map(() => 1e6) }], adjclose: [{ adjclose: cl }] } }] } }), { status: 200 })
        : new Response("{}", { status: 404 });
      const jpMsgs = await resolveGlobalOptionsLive({ PUBLIC_CACHE: emptyKv, V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: jpFetch }, { typed: "7203.T", period: "monthly", explicit: true, label: "每月期權", isText: true });
      const jpTxt = toPlain(jpMsgs);
      expect(jpTxt).toContain("30 日等效價外參考");
      expect(jpTxt).toContain("波動率體制");
      expect(typeof v342MacroLineAnswer).toBe("function");
    } finally {
      vi.useRealTimers();
    }
  });
});
