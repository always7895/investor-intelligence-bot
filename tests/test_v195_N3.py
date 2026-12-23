"""v19.5.0 owner N3: official announcements for companies outside the US, with a tone only from closed rules."""
import json
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import nonus_events as ne  # noqa: E402

NOW = datetime(2026, 12, 23, 16, 0, tzinfo=timezone.utc)
ALL = {"TWSE", "TPEx", "DART", "AFM"}

# Real subject lines (TWSE/TPEx lists of 2026-09-15 .. 2026-12-22 and filings found by search): (tone, clause, subject, detail)
TW = [
    ("-", 26, "本公司網路資安事件說明", ""),
    ("-", 26, "公司部分資訊系統遭受網路攻擊", ""),
    ("-", 51, "公告本公司土城中山廠火災情形及因應措施", ""),
    ("-", 51, "(補充公告)公告本公司岡山廠部份產線停產及部份員工資遣相關事宜。", ""),
    ("-", 26, "本公司接獲新北市政府裁處罰鍰新臺幣200萬元", ""),
    ("-", 53, "公告本公司上櫃有價證券經櫃買中心通知列為繼續變更交易方法", ""),
    ("-", 1, "公告本公司接獲櫃買中心通知股票停止買賣日期", ""),
    ("-", 30, "公告本公司董事會決議重編114年第三季合併與第四季個體及合併財務報告說明", ""),
    ("-", 2, "公告本公司收到法院執行命令", ""),
    ("+", 51, "本公司公告取得國內某上市製造業集團旗下子公司訂單", ""),
    ("+", 51, "公告本公司獲選為「高雄市左營區果貿段2地號等2筆土地都市更新事業公開評選實施者案」之最優申請人。", ""),
    ("+", 10, "本公司新藥PS1用於第二型糖尿病之台灣二期臨床試驗IND申請，今日已獲得台灣衛生福利部食品藥物管理署(TFDA)核准", ""),
    ("+", 2, "公告本公司接獲最高法院書記廳通知本公司三審勝訴", ""),
    ("+", 35, "公告本公司董事會決議買回公司庫藏股事宜", "2.買回股份目的:維護公司信用及股東權益"),
    ("0", 35, "公告本公司董事會決議買回庫藏股", "2.買回股份目的:轉讓股份予員工"),
    ("0", 35, "公告本公司第九次買回公司股份期間屆滿及執行情形", "2.買回股份目的:維護公司信用及股東權益"),
    ("0", 51, "本公司配合114年第三季及第四季合併財報重編，更正本公司114年7至12月營收公告", ""),
    ("0", 20, "本公司訂購機器設備公告", ""),
    ("0", 51, "公告本公司董事會決議與供應商簽訂產能採購合約", ""),
    ("0", 20, "公告本公司取得高雄新市鎮第1期發展區產業專用區地上權標案", ""),
    ("0", 10, "本公司授權夥伴Sandoz已向加拿大醫療衛生主管機關提交生物相似藥EG12014藥證申請", ""),
    ("0", 11, "公告本公司董事會決議辦理現金增資發行新股", ""),
    ("0", 12, "公告本公司召開法人說明會相關資訊", ""),
    ("0", 51, "公告因颱風停班，股利發放順延", ""),
    ("0", 51, "公告本公司廠房火災後承接客戶訂單之安排", ""),
    ("0", 51, "澄清媒體報導本公司取得大客戶訂單", ""),
]
KR = [
    ("+", "단일판매ㆍ공급계약체결", "簽訂銷售或供貨合約"),
    ("+", "단일판매·공급계약체결(자율공시)", "簽訂銷售或供貨合約"),
    ("+", "단일판매ㆍ공급계약체결(자회사의주요경영사항)", "子公司簽訂銷售或供貨合約"),
    ("0", "[기재정정]단일판매ㆍ공급계약체결", "簽訂銷售或供貨合約（更正）"),
    ("0", "주요사항보고서(유상증자결정)", "決定現金增資"),
    ("0", "주식소각결정(상환전환우선주)", "決定註銷自家股票"),
    ("0", "주권매매거래정지(주식의병합,분할등전자등록변경,말소)", "股票暫停交易"),
    ("-", "주권매매거래정지(상장폐지사유발생)", "因下市事由停止交易"),
    ("-", "불성실공시법인지정예고(공시번복)", "交易所預告列為揭露不實公司"),
    ("0", "공정거래자율준수프로그램운영현황(안내공시)", "韓文公告：공정거래자율준수프로그램운영현황(안내공시)"),
]


def tw_list(*items, tpex=False):
    code, subject = ("SecuritiesCompanyCode", "主旨") if tpex else ("公司代號", "主旨 ")
    return json.dumps([{"發言日期": day, "發言時間": clock, code: symbol, subject: text, "符合條款": f"第{clause}款", "說明": detail}
                       for day, clock, symbol, text, clause, detail in items], ensure_ascii=False).encode()


def rss(*items, title="DART : (유가)SK하이닉스의 공시"):
    body = "".join(f"<item><title>(유가)SK하이닉스 - {form}</title><link>https://dart.fss.or.kr/api/link.jsp?rcpNo={n:014d}</link>"
                   f"<pubDate>{when}</pubDate></item>" for n, (when, form) in enumerate(items, 1))
    return f"<?xml version='1.0' encoding='UTF-8'?><rss><channel><title>{title}</title>{body}</channel></rss>".encode()


SEARCH = "<a href=\"javascript:select('00164779');\">SK</a></span></td>\n<td>000660</td>".encode()
AFM = ("\"Publicatie datum\";\"Statutaire naam\";\"Titel\"\r\n"
       + "\"2026-12-17 18:05:00\";\"BE Semiconductor Industries N.V.\";\"Announces Transactions Under Share Repurchase Program\"\r\n"
       + "\"2026-12-01 07:00:00\";\"BE Semiconductor Industries N.V.\";\"BE wins ?5 million grant\"\r\n"
       + "\"2020-01-01 07:00:00\";\"Other N.V.\";\"Old\"\r\n" * 1000).encode("cp1252")


class Web:
    """Stands in for every source; `broken` hosts fail."""

    def __init__(self, broken=()):
        self.calls, self.broken = [], broken

    def __call__(self, url, data=None):
        self.calls.append(url)
        if any(b in url for b in self.broken):
            raise RuntimeError("HTTP 503")
        if "twse" in url:
            return tw_list(("1151222", "93000", "2330", "本公司發生資安事件", 26, ""), ("1151222", "170000", "2330", "本公司董事異動", 6, ""))
        if "tpex" in url:
            return tw_list(("1151222", "93000", "3680", "公告本公司總經理異動", 6, ""), tpex=True)
        if "search.ax" in url:
            assert b"textCrpNm=000660" in data
            return SEARCH
        return rss(("Tue, 22 Dec 2026 23:10:00 GMT", "단일판매ㆍ공급계약체결")) if "companyRSS" in url else AFM


@pytest.fixture
def root(tmp_path):
    cache = tmp_path / "data/cache"
    cache.mkdir(parents=True)
    (cache / "active_pool.json").write_text(json.dumps({"global_top20": [{"symbol": "000660.KS"}, {"symbol": "BESI.AS"}, {"symbol": "MU"}]}), "utf-8")
    (cache / "identity_shards_latest.json").write_text(json.dumps({"symbol_shards": {"B": {"rows": [
        ["BESI", "EURONEXT AMSTERDAM", "EUROPE", "Netherlands", "BE SEMICONDUCTOR", None, "COMMON_STOCK", "EUR", 8, None]]}}}), "utf-8")
    return tmp_path


def save(root, doc):
    (root / ne.OUTPUT).write_text(json.dumps(doc), "utf-8")


def quiet(_seconds):
    return None


@pytest.mark.parametrize("tone,clause,subject,detail", TW)
def test_taiwan_tone_comes_only_from_the_closed_rules(tone, clause, subject, detail):
    assert ne.tw_tone(subject, clause, detail) == tone


@pytest.mark.parametrize("tone,form,text", KR)
def test_korean_form_name_gives_tone_and_chinese_text(tone, form, text):
    assert ne.kr_text(form) == (tone, text)


def test_every_source_fills_its_rows_and_the_card_says_why_a_market_is_empty(root):
    doc, requests, failed = ne.collect(root, NOW, Web(), allowed=ALL, sleep=quiet)
    assert not failed and requests == 5
    assert doc["rows"]["2330.TW"] == [
        ["2026-12-22", "0", "本公司董事異動", "TWSE", ne.TW_LINK + "2330"],
        ["2026-12-22", "-", "本公司發生資安事件", "TWSE", ne.TW_LINK + "2330"]]
    assert doc["rows"]["3680.TWO"][0][3] == "TPEx"
    # 23:10 GMT is already the next day in Seoul
    assert doc["rows"]["000660.KS"] == [["2026-12-23", "+", "簽訂銷售或供貨合約", "DART", "https://dart.fss.or.kr/api/link.jsp?rcpNo=" + "1".zfill(14)]]
    assert [r[2] for r in doc["rows"]["BESI.AS"]] == ["買回自家股票公告", "英文公告：BE wins 5 million grant"]
    assert ".T" in doc["no_source"] and ".TW" not in doc["no_source"]
    assert [ne.card_note(doc, s, NOW) for s in ("6857.T", "2330.TW", "MU", "005930.KS")] == [ne.NO_SOURCE, None, None, "尚未查詢本公司公告"]
    assert "起未更新" in ne.card_note(doc, "2330.TW", NOW + timedelta(days=5))
    assert ne.card_events(doc, "2330.TW", NOW, 1)[0][1] == "-", "bad news goes before neutral news"
    save(root, doc)
    assert ne.seal_events(root, NOW)["2330.TW"][1] == ["2026-12-22", "利空：本公司發生資安事件", None, 0]
    assert ne.seal_events(root, NOW + timedelta(days=8)) == {}, "a dead collector must not keep old news on the cards"


def test_a_broken_source_keeps_its_old_rows_and_stops_nothing(root, monkeypatch):
    save(root, ne.collect(root, NOW, Web(), allowed=ALL, sleep=quiet)[0])
    later = NOW + timedelta(hours=21)
    doc, _, failed = ne.collect(root, later, Web(broken=("twse", "dart")), allowed=ALL, sleep=quiet)
    assert failed == ["TWSE", "DART"]
    assert "2330.TW" in doc["rows"] and "000660.KS" in doc["rows"]
    assert doc["sources"]["TWSE"]["status"] == "FAIL" and doc["sources"]["TWSE"]["at"] == "2026-12-23T16:00:00Z"
    assert doc["sources"]["TPEx"]["at"] == "2026-12-24T13:00:00Z"
    monkeypatch.setattr(ne, "admitted", lambda *_: set())
    assert ne.run(root, later, sleep=quiet) == "FAILED:RIGHTS_NOT_ADMITTED"
    monkeypatch.setattr(ne, "admitted", lambda *_: ALL)
    assert ne.run(root, later, fetch=Web(broken=("",)), sleep=quiet) == "FAILED:TWSE,TPEx,AFM,DART"
    assert "2330.TW" in ne.load(root)["rows"]


def test_no_right_no_request(root):
    web = Web()
    doc, requests, _ = ne.collect(root, NOW, web, allowed={"TWSE"}, sleep=quiet)
    assert requests == 1 and "twse" in web.calls[0]
    assert ne.card_note(doc, "000660.KS", NOW) == ne.NO_SOURCE


def test_the_right_to_use_a_source_expires():
    assert ne.admitted(ROOT, NOW) >= {"TWSE", "TPEx", "AFM"}
    assert ne.admitted(ROOT, datetime(2027, 12, 24, tzinfo=timezone.utc)) == set()


def test_a_wrong_company_is_never_attached():
    assert ne.kr_corp(SEARCH, "000661") is None and ne.kr_corp(SEARCH, "000660") == "00164779"
    with pytest.raises(ValueError):
        ne.kr_rows(rss(title="DART : 동 회사는 존재하지 않는 회사입니다."), "1")
    # one short word is not enough, and two issuers with the same start are ambiguous
    assert ne.afm_rows(AFM, {"BE.AS": "BE"}) == {"BE.AS": None}
    assert ne.afm_rows(AFM.replace(b"Other N.V.", b"BE Semiconductor Tools N.V."), {"BESI.AS": "BE SEMICONDUCTOR"}) == {"BESI.AS": None}


def test_a_changed_list_format_fails_instead_of_publishing_a_part():
    good = ("1151222", "93000", "2330", "本公司董事異動", 6, "")
    with pytest.raises(ValueError):
        ne.tw_rows(tw_list(good, ("2026/12/22", "93000", "2331", "x", 6, "")), "TWSE")
    with pytest.raises(ValueError):
        ne.tw_rows(b"[]", "TWSE")


def test_special_characters_and_the_length_limit():
    assert ne.tw_subject("公告本公司背書保證&#12198;額達\r\n「公開發&#12175;公司」") == "公告本公司背書保證金額達「公開發行公司」"
    for text in ("公" * 61, "𠮷" * 40, "公" * 58 + "e\u0301\u0301\u0301"):
        short = ne.cut(text)
        assert len(short.encode("utf-16-le")) <= 120 and short.endswith("…") and "\ufffd" not in short
        assert short.encode("utf-8")
    assert ne.cut("公" * 60) == "公" * 60


def test_property_rows_stay_bounded_sorted_unique_and_keep_toned_news():
    rng = random.Random(1950)
    today = date(2026, 12, 24)
    for _ in range(400):
        make = lambda n: [[(today - timedelta(days=rng.randint(-2, 40))).isoformat(), rng.choice("+-000"), f"t{rng.randint(0, 9)}", "TWSE", "u"] for _ in range(n)]  # noqa: E731
        old, new = make(rng.randint(0, 8)), make(rng.randint(0, 8))
        rows = ne.merge(old, new, today)
        days = [r[0] for r in rows]
        assert len(rows) <= ne.KEEP_ROWS and days == sorted(days, reverse=True)
        assert len({(r[0], r[2]) for r in rows}) == len(rows)
        assert all("2026-11-24" <= d <= "2026-12-25" for d in days)
        assert ne.merge(rows, new, today) == rows, "reading the same list again changes nothing"
        dropped = [r for r in [*new, *old] if "2026-11-24" <= r[0] <= "2026-12-25" and (r[0], r[2]) not in {(k[0], k[2]) for k in rows}]
        if any(r[1] == "0" for r in rows):
            seen = {}
            for r in [*new, *old]:
                seen.setdefault((r[0], r[2]), r)
            assert not [r for r in dropped if seen[(r[0], r[2])][1] != "0"], "neutral news never displaces good or bad news"


@pytest.mark.parametrize("broken", [(), ("twse", "tpex"), ("dart",), ("",)])
def test_property_hourly_runs_never_pass_the_daily_request_limit(root, broken):
    pool = {"global_top20": [{"symbol": f"{n:06d}.KS"} for n in range(3)] + [{"symbol": "BESI.AS"}],
            "discovery_radar": [{"symbol": f"{n:06d}.KQ"} for n in range(3, 27)]}
    (root / "data/cache/active_pool.json").write_text(json.dumps(pool), "utf-8")

    class Any(Web):
        def __call__(self, url, data=None):
            if data and not self.broken:
                self.calls.append(url)
                code = data.decode().split("textCrpNm=")[1][:6]
                return SEARCH.replace(b"000660", code.encode())
            return super().__call__(url, data)

    start = datetime(2026, 12, 24, tzinfo=timezone.utc)
    for day in range(4):
        web = Any(broken)
        for hour in range(24):
            doc = ne.collect(root, start + timedelta(days=day, hours=hour), web, allowed=ALL, sleep=quiet)[0]
            save(root, doc)
        taiwan = sum("twse" in u for u in web.calls)
        assert len(web.calls) <= ne.REQUESTS_PER_DAY and taiwan >= 3
    if not broken:
        age = {s: start + timedelta(days=4) - datetime.fromisoformat(c["at"]) for s, c in doc["companies"].items()}
        assert len(age) == 28 and max(age.values()) < timedelta(days=3), "every pool company gets its turn"
        assert all(age[f"{n:06d}.KS"] <= timedelta(days=1) for n in range(3)), "card companies are read every day"
