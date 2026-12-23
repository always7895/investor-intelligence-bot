// @ts-nocheck
// v19.5.0 fixes of the live card, live options and the name resolver.
import {describe, expect, it, vi} from "vitest";
import {assertLineMessages} from "../src/line-messages";
import {buildLiveGlobalCompanyMessages, liveOptionCycle, normSym, parseChart, parseFundamentals, resolveMultilingualSymbol, serenityQuickScreen, twZhName} from "../src/v213/global-live";
import {adrNote, adrRoute, bsPriceDelta, buildCoveredCallMessages, optionsCommandAnswer, parseOptionQuote} from "../src/v213/options-products";
import {utf8Bytes} from "../src/v213/shared-kit";
import {pinPublicSnapshot} from "../src/v213/snapshot-seal";
import {v342BareTickerToken, v342QueryKind} from "../src/v213/v342-sec-growth";
import {ask, asKv, chart, emptyView, envOf, fakeFetch, FRIEND, kvOf, lineWorld, optionsDoc, OWNER, pairOwner, rng, sealedStore, stubCaches, textOf, tsRow, yahooAuth} from "./test-harness";
import worker from "../src/v213/v342-production-worker";

const DAY = 86400;
const day = (n, base = "2026-09-30") => new Date(Date.parse(base) - n * DAY * 1000).toISOString().slice(0, 10);
const fund = (rows, {px = 10, ccy = "USD", sym = "ZZ", mcap = null, splits = []} = {}) =>
  parseFundamentals({timeseries: {result: Object.entries(rows).map(([type, xs]) => tsRow(type, xs))}}, px, ccy, sym, mcap, splits);
const live = fetchFn => ({V342_GLOBAL_LIVE_ENABLED: "true", GLOBAL_LIVE_FETCH: fetchFn});
const quote = (symbol, longname, exchange = "NMS") => ({symbol, longname, exchange, quoteType: "EQUITY"});

describe("live fundamentals", () => {
  it("falls back to a share count 330 to 470 days back before the stale annual pair", () => {
    // HANZA.ST: no count within a year +-25 days, two equal fiscal-year counts
    const shares = [[day(456), 45959340], [day(273), 45959340], [day(0), 62741350]];
    expect(fund({quarterlyOrdinarySharesNumber: shares, annualOrdinarySharesNumber: [["2024-12-31", 43643115], ["2025-12-31", 45959340]]}).sharesYoy).toBeCloseTo(0.3651, 4);
  });

  it("explains a share jump by a split only when Yahoo left the old count unadjusted", () => {
    const random = rng(1951);
    for (let i = 0; i < 300; i++) {
      const split = [2, 3, 5, 10, 0.1, 0.05][Math.floor(random() * 6)];
      const growth = -0.05 + random() * 0.15;
      const yoy = (old, date) => fund({quarterlyOrdinarySharesNumber: [[day(365), old], [day(0), 1e6 * split * (1 + growth)]]}, {splits: [[date, split]]}).sharesYoy;
      expect(yoy(1e6, day(100))).toBeCloseTo(growth, 9); // count still on the old basis
      expect(yoy(1e6 * split, day(100))).toBeCloseTo(growth, 9); // Yahoo already restated it
      expect(yoy(1e6, day(400))).toBeCloseTo(split * (1 + growth) - 1, 6); // split outside the window explains nothing
    }
  });

  it("drops negative revenue quarters, keeps zero", () => {
    const q = v => [[day(456), 38e6], [day(365), 39e6], [day(273), 39e6], [day(182), 40e6], [day(92), 41e6], [day(0), v]];
    const bad = fund({quarterlyTotalRevenue: q(-39e6)});
    expect(bad.revYoyQ).toBeGreaterThan(-1);
    expect(bad.asOf).toBe(day(92));
    expect(fund({quarterlyTotalRevenue: q(0)}).asOf).toBe(day(0));
  });

  it("finds the prior-year total from a fiscal year that ends up to 100 days away", () => {
    const rows = {
      quarterlyTotalRevenue: [[day(365), 1e3], [day(273), 90e3], [day(182), 95e3], [day(92), 98e3], [day(0), 480e3]],
      annualTotalRevenue: [["2025-12-31", 100e3]],
    };
    const near = fund(rows), far = fund({...rows, annualTotalRevenue: [["2026-01-31", 100e3]]});
    expect(near.forensicFlags).toContain("TINY_BASE_YOY_CLAMP");
    expect(near.revYoy).toBeLessThan(10);
    expect(far.revYoy).toBeCloseTo(479, 6);
  });

  it("FCF margin needs operating cash flow and CapEx of one period, or Yahoo's own free cash flow", () => {
    const random = rng(1952);
    for (let i = 0; i < 200; i++) {
      const annual = random() < 0.5, prefix = annual ? "annual" : "quarterly";
      const dates = annual ? ["2025-12-31"] : [day(273), day(182), day(92), day(0)];
      const has = {cfo: random() < 0.5, capex: random() < 0.5, fcf: random() < 0.5};
      const cfo = 40 + random() * 20, capex = -(5 + random() * 10), fcf = 1 + random() * 5;
      const rows = {[`${prefix}TotalRevenue`]: dates.map(d => [d, 100])};
      if (has.cfo) rows[`${prefix}OperatingCashFlow`] = dates.map(d => [d, cfo]);
      if (has.capex) rows[`${prefix}CapitalExpenditure`] = dates.map(d => [d, capex]);
      if (has.fcf) rows[`${prefix}FreeCashFlow`] = dates.map(d => [d, fcf]);
      const expected = has.cfo && has.capex ? (cfo + capex) / 100 : has.fcf ? fcf / 100 : null;
      const got = fund(rows).fcfm;
      expected === null ? expect(got, JSON.stringify(has)).toBeNull() : expect(got).toBeCloseTo(expected, 9);
    }
  });

  it("computes a market cap only when the quote is in the currency of its listing", () => {
    const home = {"2330.TW": "TWD", "7203.T": "JPY", "SAP.DE": "EUR", ZZ: "USD"};
    for (const [sym, local] of Object.entries(home)) for (const ccy of ["TWD", "JPY", "EUR", "USD"]) for (const mcap of [999, null]) {
      const got = fund({annualTotalRevenue: [["2025-12-31", 100, local]], quarterlyOrdinarySharesNumber: [["2025-12-31", 7, local]]}, {ccy, sym, mcap}).mcap;
      expect(got, `${sym} ${ccy} ${mcap}`).toBe(mcap ?? (ccy !== local ? null : 70));
    }
  });
});

describe("live chart", () => {
  const T0 = 1.76e9;
  const bars = (closes, extra = {}) => parseChart({chart: {result: [{meta: {currency: "USD"}, timestamp: closes.map((_, i) => T0 + i * DAY), indicators: {quote: [{close: closes}]}, ...extra}]}}, "ZZ");

  it("warns about a crash only while the stock never regained 85% of the prior close", () => {
    const random = rng(1953);
    for (let i = 0; i < 200; i++) {
      const recovery = 40 + random() * 80;
      const closes = [100, 100, 50, 45, recovery, recovery * 0.7, recovery * 0.5];
      expect(Boolean(bars(closes).acuteBreak), String(recovery)).toBe(recovery < 85);
    }
  });

  it("returns split events with their session date", () => {
    expect(bars([1, 2, 3], {events: {splits: {[T0]: {date: T0, numerator: 10, denominator: 1}, bad: {date: T0}}}}).splits).toEqual([["2025-10-09", 10]]);
    expect(bars([1, 2, 3]).splits).toEqual([]);
  });

  it("names the fiscal-year margin in the Serenity line", () => {
    const lines = serenityQuickScreen({sym: "ZZ", fin: {revA: [100, 120], opA: [10, 24], ccy: "USD"}, px: 1, lo52: 1, hi52: 2}).lines.join("\n");
    expect(lines).toContain("（年度營益率 +20.0%");
  });

  it("says a newer quarter may exist when the latest one on a US card is over 137 days old", () => {
    const card = (sym, asOf) => textOf(buildLiveGlobalCompanyMessages({
      ...bars([1, 2, 3]), sym, name: "Example", ccy: "USD", exch: "NMS", type: "EQUITY", date: "2026-12-23", edge: null,
      fin: fund({quarterlyTotalRevenue: [["2025-07-31", 50], [asOf, 100]]}),
    }));
    expect(card("ZZ", "2026-07-31")).toContain("期末 2026-07-31，可能已有更新一季");
    expect(card("ZZ", "2026-10-31")).not.toContain("可能已有更新一季");
    expect(card("ZZ.L", "2026-07-31")).not.toContain("可能已有更新一季"); // many foreign companies report half-years
  });
});

describe("live options", () => {
  const NOW = Date.parse("2026-12-10T15:30:00Z");
  const SPOT = 100;
  const at = iso => vi.setSystemTime(Date.parse(iso));
  const seconds = iso => Date.parse(iso) / 1000;
  const price = (strike, put, days, iv = 0.6) => bsPriceDelta(SPOT, strike, days / 365, iv, put, 0.042)[0];
  const leg = (strike, put, days, {width = 0.1, openInterest = 100, ...extra} = {}) => {
    const mid = price(strike, put, days);
    return {strike, bid: +(mid * (1 - width / 2)).toFixed(2), ask: +(mid * (1 + width / 2)).toFixed(2), openInterest, volume: 5, contractSize: "REGULAR", lastTradeDate: NOW / 1000 - 3600, ...extra};
  };
  const strikes = [80, 84, 88, 90, 92, 94, 96, 104, 106, 108, 110, 112, 116, 120, 126, 132];
  const legs = (days, option) => ({
    calls: strikes.filter(k => k > SPOT).map(k => leg(k, false, days, option?.(k, false))),
    puts: strikes.filter(k => k < SPOT).map(k => leg(k, true, days, option?.(k, true))),
  });
  const yahoo = (symbol, expiry, chain) => [new RegExp(`finance/options/${symbol}\\?`), {optionChain: {result: [{
    quote: {regularMarketPrice: SPOT, currency: "USD"}, expirationDates: [seconds(expiry)], options: [{expirationDate: seconds(expiry), ...chain}],
  }]}}];
  const nasdaqRows = (root, expiry, days, scale = 1) => {
    const {calls, puts} = legs(days), code = expiry.slice(2).replaceAll("-", "");
    const cells = (side, l) => l && {[`${side}_Bid`]: (l.bid * scale).toFixed(2), [`${side}_Ask`]: (l.ask * scale).toFixed(2), [`${side}_Openinterest`]: "100", [`${side}_Volume`]: "5"};
    return strikes.map(k => ({expirationDate: expiry, strike: String(k), drillDownURL: `/x/${root}--${code}c${k}`, ...cells("c", calls.find(l => l.strike === k)), ...cells("p", puts.find(l => l.strike === k))}));
  };
  const nasdaq = rows => ({data: {lastTrade: `LAST TRADE: $${SPOT} (AS OF DEC 10, 2026)`, table: {rows}}});
  const cycle = async (symbol, period, routes) => {
    stubCaches();
    const net = fakeFetch([...yahooAuth("CRUMB"), ...routes]);
    return {quote: await liveOptionCycle(live(net.fn), symbol, period, net.fn), urls: net.calls.map(c => c.url)};
  };

  // The rule of scripts/build_market_quotes_options.py _sell_limit, written out independently.
  const sellLimit = (bid, ask) => {
    const spread = (ask - bid) / ((bid + ask) / 2);
    const raw = spread > 0.4 ? bid : spread > 0.2 ? bid + (ask - bid) / 4 : (bid + ask) / 2;
    return Math.max(bid, Math.floor(raw * 100 + 1e-6) / 100);
  };

  it("publishes only liquid legs, priced by the sealed-card limit rule", async () => {
    at("2026-12-10T15:30:00Z");
    const random = rng(1954);
    let seen = 0;
    for (let i = 0; i < 40; i++) {
      const chain = legs(36, () => ({width: random() * 0.9, openInterest: Math.floor(random() * 12)}));
      const {quote} = await cycle("ZZ", "monthly", [yahoo("ZZ", "2027-01-15", chain)]);
      if (!quote) continue;
      const calls = Object.fromEntries(quote.suggestions.map(s => [s.role, s]));
      const sold = [...quote.suggestions, ...(quote.strategies.csp.suggestions ?? [])];
      for (const s of sold) {
        seen++;
        const row = [...chain.calls, ...chain.puts].find(l => l.strike === s.strike);
        expect((s.ask - s.bid) / ((s.ask + s.bid) / 2)).toBeLessThanOrEqual(0.6 + 1e-9);
        expect(s.bid).toBeGreaterThanOrEqual(0.05);
        expect(row.openInterest).toBeGreaterThanOrEqual(1);
        expect(s.limit_price).toBeCloseTo(sellLimit(s.bid, s.ask), 9);
      }
      if (calls.HIGH_STRIKE) expect(calls.HIGH_STRIKE.delta).toBeLessThanOrEqual(0.2);
      if (calls.BALANCED) {
        expect(calls.BALANCED.strike).toBeLessThan(calls.HIGH_STRIKE.strike);
        expect(calls.BALANCED.limit_price).toBeGreaterThan(calls.HIGH_STRIKE.limit_price);
      }
    }
    expect(seen).toBeGreaterThan(60);
  });

  it.each([
    ["last traded before a split", {lastTradeDate: NOW / 1000 - 40 * DAY}],
    ["is a mini contract", {contractSize: "MINI"}],
  ])("skips a Yahoo contract that %s and uses Nasdaq", async (_name, ghost) => {
    at("2026-12-10T15:30:00Z");
    const routes = [yahoo("ZZ", "2027-01-15", legs(36, () => ghost)), [/api\.nasdaq\.com/, nasdaq(nasdaqRows("zz", "2027-01-15", 36))]];
    expect((await cycle("ZZ", "monthly", routes)).quote.provider_id).toBe("nasdaq_public_option_chain");
    expect((await cycle("ZZ", "monthly", [yahoo("ZZ", "2027-01-15", legs(36)), routes[1]])).quote.provider_id).toBe("yahoo_finance_option_chain");
  });

  it("ignores adjusted contracts (numbered roots) of the Nasdaq chain", async () => {
    at("2026-12-10T15:30:00Z");
    const good = nasdaqRows("azn", "2027-01-15", 36), adjusted = nasdaqRows("azn1", "2027-01-15", 36, 9);
    const run = async rows => (await cycle("AZN", "monthly", [[/api\.nasdaq\.com/, nasdaq(rows)]])).quote;
    expect((await run([...adjusted, ...good])).suggestions).toEqual((await run(good)).suggestions);
    expect(await run(adjusted)).toBeNull();
  });

  it("asks Nasdaq for an ETF chain when the stock chain does not exist", async () => {
    at("2026-12-10T15:30:00Z");
    const {quote, urls} = await cycle("SPY", "monthly", [[/assetclass=stocks/, {data: null, status: {rCode: 400}}], [/assetclass=etf/, nasdaq(nasdaqRows("spy", "2027-01-15", 36))]]);
    expect(quote.provenance).toContain("/market-activity/etf/spy/");
    expect(quote.suggestions.length).toBeGreaterThan(0);
    expect(urls.filter(u => u.includes("api.nasdaq.com"))).toHaveLength(2);
  });

  it("monthly means the nearest standard monthly expiry, as on sealed cards", async () => {
    at("2026-12-10T15:30:00Z");
    const rows = [...nasdaqRows("zz", "2026-12-18", 8), ...nasdaqRows("zz", "2027-01-15", 36)];
    expect((await cycle("ZZ", "monthly", [[/api\.nasdaq\.com/, nasdaq(rows)]])).quote.expiry).toBe("2026-12-18");
  });

  it("shows IV/HV20 only when the day count is not too coarse", () => {
    const quote = dte => ({...optionsDoc().options.NVDA.monthly, dte, historical_volatility: {hv20: 0.4}});
    expect(textOf(buildCoveredCallMessages(quote(26), "每月期權"))).toContain("IV/HV20");
    expect(textOf(buildCoveredCallMessages(quote(1), "每週期權"))).not.toContain("IV/HV20");
  });

  it("an English company name reaches the option chain of its ticker", async () => {
    stubCaches(); // default test clock: the sealed option document is fresh and does not list the ticker
    const net = fakeFetch([...yahooAuth("CRUMB"), [/search\?q=NETFLIX/i, {quotes: [quote("NFLX", "Netflix, Inc.")]}], yahoo("NFLX", "2026-12-18", legs(26))]);
    const env = await envOf({"v213:options:v2": optionsDoc()}, live(net.fn));
    const reply = await ask(env, "Netflix 每月期權");
    assertLineMessages(reply);
    expect(textOf(reply)).toContain("NFLX 延遲公開報價");
    expect(textOf(await ask(env, "ZZZZQ 每月期權"))).toContain("期權報價不可用");
  });

  it("the ADR note denies a realtime source only", () => {
    expect(adrNote(adrRoute("2330.TW"))).toContain("台股個股期權沒有本服務可用的即時報價來源");
  });
});

describe("name resolver", () => {
  const find = (query, routes) => resolveMultilingualSymbol(query, {fetchFn: fakeFetch(routes).fn, cache: null});
  const kind = text => v342QueryKind({normalized: text});

  it("prefers the company name over a foreign ticker that starts with the typed word", async () => {
    const search = quotes => [[/finance\/search/, {quotes}]];
    expect((await find("Visa", search([quote("V", "Visa Inc."), quote("VISA.TO", "VISA CDR (CAD HEDGED)", "NEO")]))).symbol).toBe("V");
    expect((await find("BASF", search([quote("BASF.NS", "Badische India", "NSI"), quote("BAS.DE", "BASF SE", "GER")]))).symbol).toBe("BAS.DE");
    expect((await find("NOVN", search([quote("NOVN.SW", "Novartis AG", "EBS")]))).symbol).toBe("NOVN.SW");
  });

  it("uses a Wikipedia page only when its own title matches and it describes a company", async () => {
    const wiki = (title, en, description) => [
      [/zh\.wikipedia/, {query: {pages: [{index: 1, langlinks: [{title: en}], varianttitles: {"zh-tw": title}, ...(description && {description})}]}}],
      [/finance\/search/, {quotes: [quote("GOLD", "Gold.com, Inc.", "NYQ"), quote("7011.T", "Mitsubishi Heavy Industries, Ltd.", "JPX")]}],
    ];
    expect(await find("黃金", wiki("黃金", "Gold", "化學元素"))).toBeNull();
    expect(await find("瓶頸股清單", wiki("寒武紀", "Cambrian", "地質時代"))).toBeNull();
    expect((await find("三菱重工", wiki("三菱重工業", "Mitsubishi Heavy Industries", "日本公司"))).symbol).toBe("7011.T");
    expect((await find("三菱重工", wiki("三菱重工業", "Mitsubishi Heavy Industries"))).symbol).toBe("7011.T");
    expect(await find("三菱", wiki("三菱集團", "Mitsubishi"))).toBeNull(); // no description: the listed name must be the same
  });

  it("reads 臺 as 台, also in the official name lists", async () => {
    const official = [[/t187ap03_L/, [{公司代號: "1301", 公司簡稱: "臺塑", 公司名稱: "臺灣塑膠工業股份有限公司"}]], [/t187ap03_O/, []]];
    expect((await find("臺積電", [])).symbol).toBe("2330.TW");
    for (const name of ["臺塑", "台塑"]) expect((await find(name, official)).symbol).toBe("1301.TW");
  });

  it("downloads only the list of the exchange in the suffix", async () => {
    for (const [sym, list] of [["1301.TW", "t187ap03_L"], ["6488.TWO", "t187ap03_O"]]) {
      const net = fakeFetch([[/t187ap03/, [{公司代號: "1301", 公司簡稱: "台塑", SecuritiesCompanyCode: "6488", CompanyAbbreviation: "環球晶"}]]]);
      await twZhName(sym, {fetchFn: net.fn, cache: null});
      expect(net.calls.map(c => c.url)).toEqual([expect.stringContaining(list)]);
    }
  });

  it("accepts share classes, new Tokyo codes, year-like codes and names with spaces or kana", () => {
    expect(["BRK.B", "bf.b", "VOLV-B.ST", "RDS.A", "7203.T"].map(normSym)).toEqual(["BRK-B", "BF-B", "VOLV-B.ST", "RDS-A", "7203.T"]);
    expect(["285A.T", "285A", "2049", "1907", "2024", "1999"].map(v342BareTickerToken)).toEqual(["285A.T", "285A", "2049", "1907", null, null]);
    for (const [name, sym] of [["Bloom Energy", "BE"], ["SK海力士", "000660.KS"], ["GE Vernova", "GEV"], ["トヨタ", "7203.T"], ["SK하이닉스", "000660.KS"]]) {
      expect(parseOptionQuote(`${name} 期權`)?.typed.toUpperCase(), name).toBe(name.toUpperCase());
      for (const text of [name, `${name} 詳情`, `公司 ${name}`]) expect(kind(text)?.ticker?.toUpperCase(), text).toBe(name.toUpperCase());
    }
    expect(kind("今天 天氣 詳情")).toBeNull();
  });

  it("opens the option lessons in simplified Chinese too", async () => {
    const view = await emptyView(), lesson = textOf(await optionsCommandAnswer(view, "期權教學"));
    for (const text of ["期权教学", "期权策略教学", "期權策略範例"]) expect(textOf(await optionsCommandAnswer(view, text))).toBe(lesson);
  });
});

describe("snapshot reads and reply limits", () => {
  it("reads immutable keys with a long edge cache, the eager ones in one call, and asks again after a miss", async () => {
    const store = kvOf(await sealedStore()), calls = [];
    const kv = {get: async (key, type) => {
      calls.push([key, type]);
      const value = await store.get(key);
      if (Array.isArray(key)) value.set(key[0], null);
      return value;
    }};
    expect((await pinPublicSnapshot({PUBLIC_CACHE: asKv(kv)})).integrity).toBe("sealed");
    expect(calls.filter(([key]) => Array.isArray(key))).toHaveLength(1);
    const retried = calls.find(([key]) => Array.isArray(key))[0][0];
    expect(calls.filter(([key]) => key === retried).map(([, type]) => type.cacheTtl)).toEqual([60]);
    for (const [key, type] of calls) if (key !== retried) expect(type?.cacheTtl, String(key)).toBe(key === "snapshot:current" ? undefined : 86400);
  });

  it("a friend's message reads one private key", async () => {
    const world = await lineWorld();
    await pairOwner(world.env);
    const read = vi.spyOn(world.priv, "get");
    expect((await world.post(worker, FRIEND, "選單")).status).toBe(200);
    expect(read).toHaveBeenCalledTimes(1);
  });

  it("limits the owner in memory, without KV traffic", async () => {
    const world = await lineWorld();
    await pairOwner(world.env);
    const writes = vi.spyOn(world.sec, "put"), replies = [];
    for (let i = 0; i < 13; i++) replies.push((await world.post(worker, OWNER, "選單")).text);
    expect(new Set(replies.slice(0, 12)).size).toBe(1);
    expect(replies[12]).not.toBe(replies[0]);
    expect(writes.mock.calls.filter(([key]) => key.startsWith("rate:"))).toEqual([]);
  });

  it("counts UTF-8 bytes like the encoder and keeps the 28,000 and 48,000 byte limits exact", () => {
    const random = rng(1955);
    for (let i = 0; i < 500; i++) {
      const text = String.fromCharCode(...Array.from({length: 30}, () => Math.floor(random() * 0x10000)));
      expect(utf8Bytes(text)).toBe(Buffer.byteLength(text));
    }
    const bubble = size => { const b = {type: "bubble", body: {type: "box", layout: "vertical", contents: [{type: "text", text: ""}]}}; b.body.contents[0].text = "x".repeat(size - utf8Bytes(b)); return b; };
    const message = sizes => [{type: "flex", altText: "a", contents: {type: "carousel", contents: sizes.map(bubble)}}];
    const frame = utf8Bytes({type: "carousel", contents: []});
    const ok = sizes => { try { assertLineMessages(message(sizes)); return true; } catch { return false; } };
    expect(ok([28000])).toBe(true);
    expect(ok([28001])).toBe(false);
    expect(ok([28000, 20000 - frame - 1])).toBe(true);
    expect(ok([28000, 20000 - frame])).toBe(false);
  });
});
