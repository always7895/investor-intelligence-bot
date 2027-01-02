"""v19.5.0 documents: README is the only prose, what it promises exists, and release notes never carry private data."""
import importlib.util
import json
import random
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
DELETED = ("CHANGELOG.md", "RUNBOOK", "SECURITY.md", "STATUS.md", "TSEM-20260909")


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem + "_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NOTES = load(ROOT / "tools/golive/release_notes.py")


# ---------------------------------------------------------------- README and scripts


def test_no_file_points_to_a_deleted_document():
    tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, encoding="utf-8").stdout.split("\n")
    found = [(name, word) for name in filter(None, tracked) if "test_" not in name and (ROOT / name).suffix in {".py", ".ps1", ".ts", ".json", ".md", ".toml"} and (ROOT / name).is_file()
             for word in DELETED if word in (ROOT / name).read_text(encoding="utf-8", errors="replace")]
    assert found == []


def test_every_command_in_the_readme_is_in_the_menu_or_help_text_and_no_menu_row_is_missing():
    ui = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text(encoding="utf-8"))["ts_ui"]
    menu = [row["text"] for row in ui["menu_actions"]]
    known = " ".join([*menu, *(row["note"] for row in ui["menu_actions"]), ui["help_tail"], (ROOT / "cloud/src/v213/v342-menu.ts").read_text(encoding="utf-8")])
    rows = [line for line in README.splitlines() if line.startswith("| `")]
    commands = [command for row in rows for command in re.findall(r"`([^`]+)`", row.split("|")[1])]
    assert len(rows) >= 8 and [c for c in commands if c not in known] == []
    assert [m for m in menu if m not in commands and m != "公司查詢"] == []  # the company card is reached by sending a code


def test_every_path_mode_and_variable_in_the_readme_exists():
    code = "\n".join(re.findall(r"`([^`\n]+)`", README)).replace("\\", "/").replace("./", "")
    names = {name for name in re.findall(r"[\w./-]+\.(?:ps1|py|toml|example)\b", code)}
    files = [p.relative_to(ROOT).as_posix() for folder in ("tools", "scripts", "cloud") for p in (ROOT / folder).glob("**/*" if folder != "cloud" else "*")] + [".env.example"]
    assert len(names) >= 9 and [n for n in names if not any(f == n or f.endswith("/" + n) for f in files)] == []
    wrapper = (ROOT / "tools/golive/v342.ps1").read_text(encoding="utf-8")
    modes = re.search(r"ValidateSet\(([^)]*)\)\]\[string\]\$Mode", wrapper)[1]
    assert set(re.findall(r"-Mode (\w+)", README)) == {"Bootstrap", "Install"} and all(f"'{m}'" in modes for m in ("Bootstrap", "Install"))
    # the README tells another operator in which files the KV namespace id stands
    namespace = re.search(r"NS='([0-9a-f]{32})'", (ROOT / "scripts/sync_sealed_snapshot_kv.py").read_text(encoding="utf-8"))[1]
    holders = [f for f in files if f.endswith((".py", ".ps1", ".ts", ".toml", ".json")) and namespace in (ROOT / f).read_text(encoding="utf-8")]
    assert sorted(holders) == ["scripts/sync_sealed_snapshot_kv.py", "tools/golive/kv_snapshot.py", "tools/golive/v342.ps1"] and all(h.replace("/", "\\") in README for h in holders)


def test_the_readme_carries_every_attribution_a_source_demands():
    providers = json.loads((ROOT / "config/public-data-provider-rights-v1.json").read_text(encoding="utf-8"))["providers"]
    ui = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text(encoding="utf-8"))["ts_ui"]
    assert all(text in ui["help_tail"] for text in ("政府資料開放授權條款", "https://data.gov.tw/license", "BLS.gov 不對擷取後的資料及其分析負責", "CC BY-SA"))
    duty = {"https://data.gov.tw/license": "此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。<https://data.gov.tw/license>"}
    name = {"twse_openapi_public": "臺灣證券交易所", "tpex_openapi_public": "證券櫃檯買賣中心", "taifex_openapi_eod": "臺灣期貨交易所", "bls_public_data_ppi": "Bureau of Labor Statistics", "frankfurter_ecb_fx": "European Central Bank", "wikidata_zh_labels": "Wikipedia (CC BY-SA 4.0"}
    open_data = [p["id"] for p in providers if p.get("rights_evidence_url") in duty]
    assert open_data and all(p in name for p in open_data)
    assert all(text in README for text in (*duty.values(), *name.values()))
    assert "BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov." in README


def test_the_security_check_works_in_an_unpacked_zip_without_git(tmp_path, monkeypatch):
    check = load(ROOT / "scripts/security_check.py")
    root = tmp_path / "data" / "unpacked"  # a parent folder with a skipped name must not hide everything
    leak = "x = r'C:" + "\\Users\\somebody\\a.txt'\n"
    for name in ("cloud/node_modules/lib/a.js", "scripts/a.py"):
        (root / name).parent.mkdir(parents=True)
        (root / name).write_text(leak, encoding="utf-8")
    monkeypatch.setattr(check, "ROOT", root)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    assert [f.replace("\\", "/").split(":")[0] for f in check.scan_repository()] == ["scripts/a.py"]


def test_the_version_is_the_same_in_every_file_that_holds_it():
    version = json.loads((ROOT / "config/v342-publication-cadence.json").read_text(encoding="utf-8"))["version"]
    places = {
        "config/bottleneck-search-catalog-v1.json": r'"version":"([\d.]+)"',
        "cloud/wrangler.v342.production.template.toml": r"\A# v([\d.]+)",
        "cloud/src/v213/v342-production-worker.ts": r'product_version:"([\d.]+)"',
        "cloud/src/v213/v342-line.ts": r"Investor Intelligence v([\d.]+)",
        "cloud/src/v213/v342-sec-growth.ts": r'version:"([\d.]+)"',
        "cloud/test/golive/l3-worker.test.ts": r'product_version:"([\d.]+)"',
    }
    assert {name: re.search(pattern, (ROOT / name).read_text(encoding="utf-8"))[1] for name, pattern in places.items()} == dict.fromkeys(places, version)
    # a new model version rebuilds the pool from nothing, so a release without a change of the selection keeps the old one
    model = json.loads((ROOT / "config/dynamic-pool-v1.json").read_text(encoding="utf-8"))["rotation"]["model_version"]
    assert [int(n) for n in model.split(".")] <= [int(n) for n in version.split(".")]


def test_remaining_readme_and_rights_claims_are_mechanically_enforced():
    """Executable enforcement for operational claims in README.md and docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md."""
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import v342_cadence as cad
    # 1. README publication UTC and Taipei hours must match v342_cadence.UTC_SLOTS
    utc_str = "、".join(f"{h:02d}" for h in cad.UTC_SLOTS)
    tpe_str = "、".join(f"{(h + 8) % 24:02d}" for h in cad.UTC_SLOTS)
    assert f"UTC {utc_str} 時（台北 {tpe_str} 時）" in README
    assert f"{cad.UTC_SLOTS[0]:02d}, {cad.UTC_SLOTS[1]:02d} and {cad.UTC_SLOTS[2]:02d} UTC" in README
    # 2. SEC_CONTACT_EMAIL declared in .env.example; release.ps1 & rollback.ps1 expose -DryRun and Get-Help
    assert "SEC_CONTACT_EMAIL=" in (ROOT / ".env.example").read_text(encoding="utf-8")
    for ps in ("tools/golive/release.ps1", "tools/golive/rollback.ps1"):
        txt = (ROOT / ps).read_text(encoding="utf-8")
        assert "$DryRun" in txt and ".SYNOPSIS" in txt, ps
    # 3. V342_KV_AUTHENTICATION_ERROR referenced in README must exist in sync_sealed_snapshot_kv.py
    assert "V342_KV_AUTHENTICATION_ERROR" in README
    assert "AUTHENTICATION_ERROR" in (ROOT / "scripts/sync_sealed_snapshot_kv.py").read_text(encoding="utf-8")
    # 4. TAIFEX stockLists page is strictly confined to contract-name listing in v345_collect.py, never quote builders
    stock_list_hits = [
        p.relative_to(ROOT).as_posix()
        for d in ("scripts", "cloud/src")
        for p in (ROOT / d).rglob("*")
        if p.is_file() and p.suffix in {".py", ".ts"} and "stockLists" in p.read_text(encoding="utf-8", errors="replace")
    ]
    assert stock_list_hits == ["scripts/v345_collect.py"]
    assert "stockLists" not in (ROOT / "scripts/build_market_quotes_options.py").read_text(encoding="utf-8")
    # 5. All pinned OPERATOR-DECISION-* IDs in rights review exist in config or Worker options admission code
    rights_txt = (ROOT / "docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md").read_text(encoding="utf-8")
    pinned_ops = set(re.findall(r"OPERATOR-DECISION-[A-Z0-9-]+", rights_txt))
    code_ops = set(re.findall(
        r"OPERATOR-DECISION-[A-Z0-9-]+",
        (ROOT / "config/public-data-provider-rights-v1.json").read_text(encoding="utf-8")
        + (ROOT / "cloud/src/v213/options-products.ts").read_text(encoding="utf-8"),
    ))
    assert len(pinned_ops) == 6 and pinned_ops <= code_ops
    # 6. .dev.vars.example declares core secrets referenced by README, and LINE pairing handler exists
    dev_vars = (ROOT / "cloud/.dev.vars.example").read_text(encoding="utf-8")
    for k in ("LINE_CHANNEL_SECRET", "LINE_CHANNEL_ACCESS_TOKEN", "TENANT_HASH_SECRET", "TENANT_DATA_ENCRYPTION_KEY", "V21_OWNER_PAIRING_CODE_HASH"):
        assert f"{k}=" in dev_vars
    assert "配對" in (ROOT / "cloud/src/v213/v342-line.ts").read_text(encoding="utf-8")
    # 7. v19.5.13 mechanized contracts: nonus_events <-> card-extras 1:1 parity, silence 45d coverage, budget reserve, denylist closure
    import nonus_events as ne
    import source_silence as ss
    ce_ts = (ROOT / "cloud/src/v213/card-extras.ts").read_text(encoding="utf-8")
    for sfx, src in ne.SOURCE_OF.items():
        assert f"{src}:" in ce_ts and f"{sfx.lstrip('.')}:" in ce_ts, (sfx, src)
    pause45 = " ".join(p for d, p in ss.OTHER if d >= 45)
    for src in ("DART", "TDNET", "HKEX", "ASX"):
        assert src in pause45, src
    assert ne.REQUESTS_PER_DAY - ne.COMPANY_STOP_AT >= 12
    deny_words = json.loads((ROOT / "config/denylist-v1.json").read_text(encoding="utf-8"))["words"]
    gl_ts = (ROOT / "cloud/src/v213/global-live.ts").read_text(encoding="utf-8")
    m_news = re.search(r'sectionHead\("最新官方公告與全球新聞[^)]+\)', gl_ts)
    assert m_news and not any(re.search(w, m_news.group(0), re.I) for w in deny_words)


def test_v19516_mechanized_doc_contracts():
    """M1-M8 mechanized contracts (v19.5.16): replaces pruned prose and locks remaining operational claims."""
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import nonus_events as ne
    import public_options_provider_gate as gate
    from datetime import date

    # M1: TAIFEX stockLists never reaches v342_sec_seal.py; taifex_openapi_eod stays strictly within EOD/market stats
    assert "stockLists" not in (ROOT / "scripts/v342_sec_seal.py").read_text(encoding="utf-8")
    providers = json.loads((ROOT / "config/public-data-provider-rights-v1.json").read_text(encoding="utf-8"))["providers"]
    taifex_p = next(p for p in providers if p["id"] == "taifex_openapi_eod")
    assert taifex_p["admitted_scopes"] and all(
        s["publication_scope"] == "public_line_display"
        and s["data_kind"] in {"exchange_eod_statistics", "exchange_market_statistics"}
        for s in taifex_p["admitted_scopes"]
    )

    # M4: Every golive .ps1 exposes Get-Help (.SYNOPSIS); every golive CLI .py exposes --help (argparse)
    for ps in ("tools/golive/v342.ps1", "tools/golive/release.ps1", "tools/golive/rollback.ps1"):
        assert ".SYNOPSIS" in (ROOT / ps).read_text(encoding="utf-8"), ps
    for py in ("tools/golive/release_notes.py", "tools/golive/build_v342_package.py", "tools/golive/kv_snapshot.py"):
        assert "argparse" in (ROOT / py).read_text(encoding="utf-8"), py

    # M5: rollback.ps1 never offers a Worker-only bypass switch
    rb_txt = (ROOT / "tools/golive/rollback.ps1").read_text(encoding="utf-8")
    assert set(re.findall(r"\[switch\](\$\w+)", rb_txt)) == {"$StandbyOff", "$DryRun"}

    # M6: Wrangler template declares 3 KV namespaces, Worker exposes /webhook, cloud/package.json defines npm test
    tmpl = (ROOT / "cloud/wrangler.v342.production.template.toml").read_text(encoding="utf-8")
    assert len(re.findall(r"\[\[kv_namespaces\]\]", tmpl)) == 3
    assert "/webhook" in (ROOT / "cloud/src/v213/v342-line.ts").read_text(encoding="utf-8")
    pkg = json.loads((ROOT / "cloud/package.json").read_text(encoding="utf-8"))
    assert isinstance(pkg.get("scripts", {}).get("test"), str) and pkg["scripts"]["test"].strip()

    # M7: BLS 35-day cache window matches code; README stays in sync with eligible macro & non-US notice venues
    assert "timedelta(days=35)" in (ROOT / "scripts/industry_rotation.py").read_text(encoding="utf-8")
    _, stats = gate._a4(ROOT, A=date(2026, 12, 26))
    for pid, label in (("fred_public_macro", "FRED"), ("eurostat_public_macro", "Eurostat"), ("nasdaq_eu_company_news", "Nasdaq EU")):
        assert pid in stats["fully_eligible_ids"] and label in README, (pid, label)
    venue_labels = {"TWSE": "臺灣證券交易所", "TPEx": "證券櫃檯買賣中心", "DART": "DART", "AFM": "AFM", "TDNET": "TDnet", "HKEX": "HKEX", "ASX": "ASX", "NASDAQ_EU": "Nasdaq EU"}
    for src in set(ne.SOURCE_OF.values()):
        assert venue_labels[src] in README, src

    # M8: .env.example & cloud/.dev.vars.example vars are all referenced in code, and nothing calls load_dotenv
    env_vars = re.findall(r"^([A-Z0-9_]+)=", (ROOT / ".env.example").read_text(encoding="utf-8"), re.M)
    py_blob = "\n".join(
        p.read_text(encoding="utf-8", errors="replace")
        for d in ("scripts", "tools", "config")
        for p in (ROOT / d).rglob("*")
        if p.is_file() and p.suffix in {".py", ".ps1", ".json"}
    )
    assert len(env_vars) >= 6 and [v for v in env_vars if v not in py_blob] == []
    assert [
        p.relative_to(ROOT).as_posix()
        for d in ("scripts", "tools")
        for p in (ROOT / d).rglob("*")
        if p.is_file() and p.suffix in {".py", ".ps1"} and "load_dotenv" in p.read_text(encoding="utf-8", errors="replace")
    ] == []
    dev_vars = re.findall(r"^([A-Z0-9_]+)=", (ROOT / "cloud/.dev.vars.example").read_text(encoding="utf-8"), re.M)
    ts_blob = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in (ROOT / "cloud/src").rglob("*.ts"))
    assert len(dev_vars) >= 6 and [v for v in dev_vars if v not in ts_blob] == []


def test_v19523_mechanized_doc_and_rights_contracts():
    """M9-M13 mechanized contracts (v19.5.23): enforces pruned prose claims in executable code & tests."""
    import sys
    from datetime import date
    sys.path.insert(0, str(ROOT / "scripts"))
    import public_options_provider_gate as gate

    # M9: CLAUDE.md is a strict 1-line @AGENTS.md pointer, and AGENTS.md stays <= 4 lines without restated paths/commands
    assert (ROOT / "CLAUDE.md").read_text(encoding="utf-8").strip() == "@AGENTS.md"
    agents_txt = (ROOT / "AGENTS.md").read_text(encoding="utf-8").strip()
    assert len(agents_txt.splitlines()) <= 4 and not re.search(r"\.(?:py|ts|ps1|json)\b", agents_txt)

    # M10: Public web visibility never grants scraping or redistribution rights (fail-closed gate enforcement)
    policy = gate.load_public_data_policy(ROOT, today=date(2026, 12, 31))
    ungranted = {
        "provider_id": "unreviewed_public_web_scrape",
        "jurisdiction": "US",
        "venue": "PUBLIC_WEB",
        "data_kind": "company_announcements",
        "publication_scope": "public_line_display",
    }
    assert gate.public_data_source_admission(ungranted, policy) is not None

    # M11: v342.ps1 enforces 64-bit Windows OS at runtime instead of relying on README prose
    v342_ps1 = (ROOT / "tools/golive/v342.ps1").read_text(encoding="utf-8")
    assert "Is64BitOperatingSystem" in v342_ps1 and "V342W_OS_UNSUPPORTED" in v342_ps1

    # M12: v342.ps1 invokes child PowerShell scripts with -NoProfile and -ExecutionPolicy Bypass automatically
    assert "'-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass'" in v342_ps1

    # M13: Total unstructured Markdown footprint stays strictly below 4,500 bytes (down from 5,566 bytes in v19.5.22)
    md_files = ["AGENTS.md", "CLAUDE.md", "docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md", "README.md"]
    assert sum((ROOT / f).stat().st_size for f in md_files) <= 4500


def test_v19524_mechanized_doc_contracts():
    """M14-M18 mechanized contracts (v19.5.24): replaces remaining pruned README/Rights prose with executable assertions."""
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import documentation_structure_gate as doc_gate
    import security_check as sec_chk
    import sync_sealed_snapshot_kv as kv_sync

    # M14: LINE /webhook route, owner pairing command, and Worker entry binding exist in executable Worker code
    line_ts = (ROOT / "cloud/src/v213/v342-line.ts").read_text(encoding="utf-8")
    worker_ts = (ROOT / "cloud/src/v213/v342-production-worker.ts").read_text(encoding="utf-8")
    assert "/webhook" in line_ts and "配對" in line_ts and "handleV342Line" in worker_ts

    # M15: .env.example & cloud/.dev.vars.example contain safe non-secret templates and golive scripts expose -DryRun
    for ex_rel in (".env.example", "cloud/.dev.vars.example"):
        ex_txt = (ROOT / ex_rel).read_text(encoding="utf-8")
        assert sec_chk.scan_text(Path(ex_rel), ex_txt) == []
    for ps_rel in ("tools/golive/v342.ps1", "tools/golive/release.ps1", "tools/golive/rollback.ps1"):
        assert "$DryRun" in (ROOT / ps_rel).read_text(encoding="utf-8"), ps_rel

    # M16: Non-broker, non-order, zero-paid-fallback hard boundary (mechanizes removed '不連券商、不下單' prose)
    for cfg_name in ("public-options-provider-candidates.json", "public-prices-provider-candidates.json"):
        cfg = json.loads((ROOT / "config" / cfg_name).read_text(encoding="utf-8"))
        for k in ("ibkr_or_broker_account_fallback", "paid_fallback", "automatic_activation", "owner_watchlist_inheritance"):
            assert cfg.get(k) is False, (cfg_name, k)
    assert sec_chk.audit_code_boundaries(ROOT) == []
    forbidden_broker = re.compile(r"\b(?:ib_insync|ib_async|ibapi|alpaca_trade_api|robin_stocks|ccxt)\b")
    for folder in ("scripts", "cloud/src"):
        for fp in (ROOT / folder).rglob("*"):
            if fp.is_file() and fp.suffix in {".py", ".ts"} and fp.name != "security_check.py":
                assert not forbidden_broker.search(fp.read_text(encoding="utf-8", errors="replace")), fp

    # M17: V342_KV_AUTHENTICATION_ERROR classification & 3-namespace Wrangler template contract
    auth_err_json = '{"success":false,"errors":[{"code":10000,"message":"Authentication error"}]}'
    assert kv_sync.classify_cli_error(auth_err_json, "") == "AUTHENTICATION_ERROR"
    tmpl = (ROOT / "cloud/wrangler.v342.production.template.toml").read_text(encoding="utf-8")
    assert set(re.findall(r'binding\s*=\s*"([A-Z0-9_]+_CACHE)"', tmpl)) == {
        "PUBLIC_CACHE",
        "TENANT_PRIVATE_CACHE",
        "EPHEMERAL_SECURITY_CACHE",
    }

    # M18: Tightened v19.5.24 Markdown & gate byte budgets (< 3,700 B total Markdown; < 1,800 B gate script; +0 anti-golf)
    findings, meta = doc_gate.audit(ROOT)
    assert findings == [] and meta["markdown_files"] == 4 and meta["markdown_bytes"] < 3700
    assert sum(doc_gate.BUDGETS.values()) <= 3700
    gate_path = ROOT / "scripts/documentation_structure_gate.py"
    gate_txt = gate_path.read_text(encoding="utf-8")
    assert gate_path.stat().st_size < 1800
    assert "[-" not in gate_txt and ".__setitem__(" not in gate_txt and "b85" + "decode" not in gate_txt


# ---------------------------------------------------------------- release_notes.py


def git(folder, *args):
    subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@example.test", *args], check=True, capture_output=True)


@pytest.fixture(scope="module")
def repo(tmp_path_factory):
    folder = tmp_path_factory.mktemp("repo")
    git(folder, "init", "-q")
    for tag, subject in (("v1.0.0", "feat: old"), ("", "fix(cards): right price"), ("", "Options: fewer calls"), ("", "test: more"), ("", "wip2"), ("v1.1.0", "feat(cards)!: earnings date")):
        git(folder, "commit", "-q", "--allow-empty", "-m", subject)
        if tag:
            git(folder, "tag", tag)
    return folder


GOOD = "本版更準。\n\nThis release is more exact than before.\n"


def run(repo, tmp_path, summary, capsys):
    (tmp_path / "s.md").write_text(summary, encoding="utf-8")
    code = NOTES.main([str(tmp_path / "s.md"), "--out", str(tmp_path / "n.md"), "--repo", str(repo)])
    return code, capsys.readouterr().err, (tmp_path / "n.md").read_text(encoding="utf-8") if (tmp_path / "n.md").exists() else None


def test_notes_hold_the_summary_and_the_commits_since_the_tag_before(repo, tmp_path, capsys):
    code, _, text = run(repo, tmp_path, GOOD, capsys)
    assert code == 0 and text.startswith(GOOD.strip())
    body = text[len(GOOD):]
    assert re.findall(r"(?m)^- (.+)$", body) == ["earnings date", "right price", "Options: fewer calls"]
    assert "v1.0.0" in body and "old" not in body and "2 more commits" in body


def test_private_data_in_any_place_stops_the_notes(repo, tmp_path, capsys):
    rng = random.Random(195)
    word = lambda: "".join(rng.choice("abcdefghijkmnpqrstuvwxyz") for _ in range(rng.randint(3, 9)))
    bad = [lambda: f"{rng.choice('CDEz')}:{rng.choice(chr(92) + '/')}{word()}", lambda: "\\\\" + word() + "\\" + word(), lambda: f"/{rng.choice(['home', 'Users'])}/{word()}",
           lambda: f"{word()}.{word()}@{word()}.{rng.choice(['com', 'com.tw'])}", lambda: f"https://{word()}.{word()}.workers.dev/x", lambda: f"{word()}.workers.dev", lambda: "sk-" + "ant-" + "Zq7Rt9Lm2X" * 3]
    for make in bad * 5:
        secret, lines = make(), GOOD.splitlines()
        place = rng.randrange(len(lines))
        lines[place] = f"{lines[place]} {rng.choice(['', '(', '`'])}{secret}"
        code, err, text = run(repo, tmp_path, "\n".join(lines), capsys)
        assert code == 1 and text is None and f"summary line {place + 1}:" in err and secret not in err, secret
    git(repo, "commit", "-q", "--allow-empty", "-m", "fix: read " + "D:" + "/x/y")
    code, err, text = run(repo, tmp_path, GOOD, capsys)
    git(repo, "reset", "-q", "--soft", "v1.1.0")
    assert code == 1 and text is None and re.search(r"commit [0-9a-f]{7,}: private path", err)


def test_harmless_text_passes_and_one_language_does_not(repo, tmp_path, capsys):
    harmless = "見 https://github.com/x/y 與 `tools/golive/v342.ps1`，比率 3:1，@vitest/mocker 4.1.12，%LOCALAPPDATA% 不變。\n"
    assert run(repo, tmp_path, GOOD + harmless, capsys)[0] == 0
    (tmp_path / "n.md").unlink()
    for summary in ("只有中文 OK。\n", "Only English words here.\n", ""):
        code, err, text = run(repo, tmp_path, summary, capsys)
        assert code == 1 and text is None and "one in English" in err
