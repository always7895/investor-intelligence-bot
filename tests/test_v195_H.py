"""v19.5.0 identity: one key per listing, no name from another company, correct Traditional Chinese."""
import json
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests")]
import build_identity_shards as bis
import core_primitives as cp
import global_universe as gu
import publish_sealed_snapshot as pub

NOW = datetime(2026, 12, 23, tzinfo=timezone.utc)
PARIS, MADRID, OSLO, FRANKFURT, NYSE = "Q2385849", "Q617426", "Q909158", "Q151139", "Q13677"


def row(ticker, venue, market, name, local=None):
    return [ticker, venue, market, "", name, local, "COMMON_STOCK", "EUR"]


def claim(exchange, ticker, label, zh=None):
    values = {"item": label, "ticker": ticker, "ex": f"http://www.wikidata.org/entity/{exchange}", "en": label}
    return {**values, "tw": zh} if zh else values


def cached_names(monkeypatch, claims):
    monkeypatch.setattr(bis, "listings", lambda fetch: claims)
    return bis._c7(m=None, p=NOW, a={}, d={})[0]["names"]


def resolve(tmp_path, monkeypatch, claims, rows, symbols):
    """The production path: names cache -> identity rows -> names_for."""
    cache, shard = tmp_path / "names.json", tmp_path / "identity.json"
    cache.write_text(json.dumps({"schema": "v213-zh-names-v1", "names": cached_names(monkeypatch, claims)}), "utf-8")
    names = bis._w(cache)[0]
    shard.write_text(json.dumps({"symbol_shards": {"X": {"rows": [[*r, 0, bis.zh_name(r, names)] for r in rows]}}}), "utf-8")
    return {s: v[0] for s, v in bis.names_for(symbols, shard, cache).items()}


def test_same_ticker_on_two_european_exchanges_keeps_two_names(tmp_path, monkeypatch):
    claims = [
        claim(MADRID, "SAN", "Banco Santander", "桑坦德銀行"),
        claim(PARIS, "SAN", "Sanofi", "賽諾菲"),
        claim(FRANKFURT, "VOW", "Volkswagen", "福斯集團"),
        claim(OSLO, "EQNR", "Equinor", "挪威國家石油"),
    ]
    rows = [
        row("SAN", "BME", "EUROPE", "Banco Santander"),
        row("SAN", "EURONEXT PARIS", "EUROPE", "SANOFI"),
        row("SAN", "BORSA ITALIANA", "EUROPE", "SAN HOLDING"),
        row("VOW", "OSLO BORS", "EUROPE", "VOW"),
        row("VOW", "XETRA", "EUROPE", "VOLKSWAGEN AG"),
        row("EQNR", "OSLO BORS", "EUROPE", "EQUINOR"),
    ]
    got = resolve(tmp_path, monkeypatch, claims, rows, ["SAN.MC", "SAN.PA", "SAN.MI", "VOW.OL", "VOW.DE", "EQNR.OL"])
    assert got == {"SAN.MC": "桑坦德銀行", "SAN.PA": "賽諾菲", "VOW.DE": "福斯集團", "EQNR.OL": "挪威國家石油"}


def test_feed_row_and_yahoo_symbol_share_one_key_on_every_venue():
    rng = random.Random(195)
    seen = {}
    for suffix, market in cp.markets_registry().items():
        if not suffix or suffix != market["canonical_suffix"]:
            continue
        for venue in market["venues"]:
            for _ in range(20):
                raw = "".join(rng.choices("ABCDEFGHJK", k=rng.randint(1, 4))) + rng.choice(["", " B", ".B", "-B", "."])
                if suffix == ".HK":
                    raw = str(rng.randint(1, 9999))
                yahoo = gu.identity_to_yahoo_symbol(raw, venue, market["market"])
                key = bis.row_key([raw, venue, market["market"]])
                assert key == bis.listing_key(yahoo), (raw, venue, yahoo)
                seen.setdefault(key, set()).add(yahoo)
    # only venues that share one national ticker list may share a key
    shared = {frozenset(s.rpartition(".")[2] for s in v) for v in seen.values() if len(v) > 1}
    assert shared <= {frozenset(p) for p in (("TW", "TWO"), ("KS", "KQ"), ("NS", "BO"), ("TO", "V"))}


def test_english_fallback_uses_the_same_venue_key():
    identity = {"symbol_shards": {"S": {"rows": [
        [*row("SAN", "BME", "EUROPE", "Banco Santander"), 0, None],
        [*row("SAN", "EURONEXT PARIS", "EUROPE", "SANOFI"), 0, None],
        [*row("NOVO B", "NASDAQ COPENHAGEN", "DENMARK", "Novo Nordisk B"), 0, None],
    ]}}}
    got = pub.english_name_fallback({}, ["SAN.PA", "NOVO-B.CO"], identity, bis.listing_key)
    assert got == {"SAN.PA": ["SANOFI", "EN"], "NOVO-B.CO": ["Novo Nordisk B", "EN"]}


def test_reused_us_ticker_does_not_carry_the_old_company_name(tmp_path, monkeypatch):
    claims = [
        claim(NYSE, "S", "Sprint Corporation", "斯普林特"),
        claim(NYSE, "S", "SentinelOne"),
        claim(NYSE, "TEN", "Tenneco", "天納克"),
        claim(NYSE, "MTB", "M&T Bank", "M&amp;T銀行"),
        claim(NYSE, "MELI", "Mercado Libre", "美卡多"),
        claim(NYSE, "AMX", "América Móvil", "美洲電信"),
        claim(NYSE, "BRK.B", "Berkshire Hathaway", "波克夏·海瑟威"),
        claim(NYSE, "GONE", "Unlisted Co", "未上市"),
    ]
    rows = [row(t, "NYSE", "US", n) for t, n in (
        ("S", "SentinelOne, Inc. Class A Common Stock"), ("TEN", "Tsakos Energy Navigation Ltd Common Shares"),
        ("MTB", "M&T Bank Corporation Common Stock"), ("MELI", "MercadoLibre, Inc. - Common Stock"),
        ("AMX", "America Movil, S.A.B. de C.V. American Depositary Shares"),
        ("BRK.B", "Berkshire Hathaway Inc. New Common Stock"))]
    got = resolve(tmp_path, monkeypatch, claims, rows, ["S", "TEN", "MTB", "MELI", "AMX", "BRK-B", "GONE"])
    assert got == {"MTB": "M&T銀行", "MELI": "美卡多", "AMX": "美洲電信", "BRK-B": "波克夏·海瑟威", "GONE": "未上市"}


@pytest.mark.skipif(sys.platform != "win32", reason="the conversion table comes from Windows")
def test_mainland_short_names_are_fully_traditional():
    pairs = dict(
        潍柴动力="濰柴動力", 泸州老窖="瀘州老窖", 中国人寿="中國人壽", 许继电气="許繼電氣", 澜起科技="瀾起科技",
        云南白药="雲南白藥", 恒瑞医药="恆瑞醫藥", 羚锐制药="羚銳製藥", 航发控制="航發控制", 沈阳机床="瀋陽機床",
        昆仑万维="崑崙萬維", 昆药集团="昆藥集團", 老板电器="老闆電器", 本钢板材="本鋼板材", 桃李面包="桃李麵包",
        两面针="兩面針", 倍轻松="倍輕鬆", 青松建化="青松建化", 建元信托="建元信託", 钱江摩托="錢江摩托",
        三只松鼠="三隻松鼠", 贵州茅台="貴州茅台", 金发科技="金發科技", 陕西煤业="陝西煤業", 汉钟精机="漢鐘精機")
    body = [{"A_STOCK_CODE": f"{600000 + i}", "SEC_NAME_CN": s} for i, s in enumerate(pairs)]
    got = [r[5] for r in bis.parse_feed("sse-listed", json.dumps({"result": body}).encode())]
    assert got == list(pairs.values())
    rng = random.Random(195)
    text = "".join(pairs)
    for _ in range(300):
        once = bis.to_traditional("".join(rng.choices(text, k=4)))
        assert bis.to_traditional(once) == once


def test_sse_b_share_row_does_not_rename_the_a_share():
    body = {"result": [
        {"A_STOCK_CODE": "600845", "STOCK_TYPE": "1", "SEC_NAME_CN": "宝信软件"},
        {"A_STOCK_CODE": "600845", "STOCK_TYPE": "2", "SEC_NAME_CN": "宝信Ｂ"}]}
    assert [r[0] for r in bis.parse_feed("sse-listed", json.dumps(body).encode())] == ["600845"]


@pytest.mark.parametrize("charset", ["cp1252", "utf-8", "utf-8-sig"])
def test_six_names_keep_their_accents(charset):
    raw = "Company;Symbol;Primary listing;Traded Currency\nNestlé AG;NESN;TRUE;CHF\nFlughafen Zürich AG;FHZN;TRUE;CHF\n"
    assert [r[4] for r in bis.parse_feed("six-listed", raw.encode(charset))] == ["Nestlé AG", "Flughafen Zürich AG"]


def test_build_writes_only_what_python_reads():
    import test_options_and_collectors as toc
    built = bis.build(toc.fetch, NOW, ({}, None), sec_cache=None)
    assert built["symbol_shards"] and not {"name_shards", "token_shards"} & set(built)


def test_us_tickers_are_not_aliases_of_foreign_listings():
    read = lambda name: json.loads((ROOT / "config" / name).read_text("utf-8"))
    aliases, cashtags = read("bottleneck-search-catalog-v1.json")["stock_aliases"], read("serenity-ticker-map-v1.json")
    assert "BYD" not in aliases and aliases["比亞迪"] == "1211.HK"
    assert "NEO" not in cashtags["cashtags"] and cashtags["names"]["neo performance"]["symbol"] == "NEO.TO"
    assert aliases["MODEXUS"] == aliases["MODINE"] == "MOD"
    assert bis._s()["KOREA:073490"] == ["LIG Accuver", "EN"] and bis._s()["KOREA:396470"] == ["WOT", "EN"]
