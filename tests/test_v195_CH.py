"""Chaos tests: break the real collector, pool, seal, options and sync code on purpose, in a temp folder.

The parent (pytest) starts one child process, because the kill switch is an audit hook and those cannot be removed.
Full run:  python -B tests/test_v195_CH.py --work <empty dir> --points 0     (0 = every kill point)
"""
from __future__ import annotations

import argparse
import contextlib
import errno
import faulthandler
import gc
import gzip
import hashlib
import http.client
import importlib
import io
import json
import os
import random
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import time
import traceback
import types
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]


class Killed(BaseException):
    """The process is gone: nothing after this may touch the disk or the network."""


class Chaos:
    """Counts every write-side effect under `root`; kills the process, or fills the disk, at effect number `at`.
    Mode "deny" counts reads instead: read number `at` fails once, as when a virus scanner or a backup holds the file."""

    WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND

    def __init__(self):
        self.on = False
        sys.addaudithook(self.hook)

    def arm(self, root, at, mode="kill", torn=b""):
        self.root, self.at, self.mode, self.torn = os.path.normcase(str(root)), at, mode, torn
        self.count, self.dead, self.where, self.on = 0, False, "", True

    def disarm(self):
        self.on = False
        return self.count

    def effect(self, name, path="", mutate=None):
        if not self.on:
            return
        if self.dead:
            raise Killed(name)
        self.count += 1
        full = self.mode == "full" and self.count >= self.at > 0
        if self.mode == "deny" and self.count == self.at:
            self.where = f"{name}:{os.path.basename(str(path))}"
            if name.startswith("sqlite3"):
                raise sqlite3.OperationalError("database is locked")
            raise PermissionError(errno.EACCES, "used by another process", str(path))
        if self.mode != "deny" and self.count == self.at or full:
            self.where = f"{name}:{os.path.basename(str(path))}"
            if mutate:
                self.on = False
                try:
                    mutate()
                finally:
                    self.on = True
            if full:
                raise OSError(errno.ENOSPC, "No space left on device", str(path))
            self.dead = True
            raise Killed(self.where)

    def hook(self, event, args):
        if not self.on:
            return
        if event == "open":
            path, mode, flags = args
            if not isinstance(path, (str, bytes)) or not isinstance(flags, int) or bool(flags & self.WRITE) == (self.mode == "deny"):
                return
            path = os.fsdecode(path)
            if not os.path.normcase(os.path.abspath(path)).startswith(self.root) or path.endswith((".lock", ".py")) or os.path.isdir(path):
                return
            writes = isinstance(mode, str) and "w" in mode
            # a kill or a full disk just after the open leaves a truncated (or NUL, after a power cut) file
            self.effect("open", path, (lambda: Path(path).write_bytes(self.torn)) if writes else None)
        elif event in ("os.rename", "os.remove", "shutil.rmtree", "os.mkdir", "sqlite3.connect"):
            if self.mode == "full" and event in ("os.remove", "shutil.rmtree", "os.rename"):
                return  # these need no space
            if self.mode == "deny" and event != "sqlite3.connect":
                return
            path = os.fsdecode(args[0]) if isinstance(args[0], (str, bytes)) else ""
            if os.path.normcase(os.path.abspath(path)).startswith(self.root):
                self.effect(event, path)


class Clock:
    """Moves the clock of every module loaded from `root`/scripts: datetime.now(), time.time() and new file times."""

    def __init__(self, root):
        self.root, self.offset, self.real, self.slept, self.real_mono = root, 0.0, time.time, 0.0, time.monotonic
        clock, plain = self, datetime

        class Meta(type):
            def __instancecheck__(cls, value):
                return isinstance(value, plain)

        class Fake(plain, metaclass=Meta):
            @classmethod
            def now(cls, tz=None):
                return plain.fromtimestamp(clock.time(), tz)

            @classmethod
            def utcnow(cls):
                return plain.fromtimestamp(clock.time(), timezone.utc).replace(tzinfo=None)

        self.fake, self.plain = Fake, plain
        time.time = self.time
        time.monotonic = lambda: self.real_mono() + self.slept
        time.sleep = self.sleep

    def time(self):
        return self.real() + self.offset

    def sleep(self, seconds):
        self.slept += max(0.0, seconds)
        self.offset += max(0.0, seconds)

    def install(self):
        scripts = str(self.root / "scripts")
        for module in list(sys.modules.values()):
            if str(getattr(module, "__file__", None) or "").startswith(scripts):
                for name, value in list(vars(module).items()):
                    if value is self.plain:
                        setattr(module, name, self.fake)

    def set(self, moment):
        self.install()
        self.offset, self.began = moment.timestamp() - self.real(), self.real()

    def stamp_files(self):
        """Files written since set() get the simulated time."""
        for path in (p for top in ("V213Runtime/data", "V342State", "Cache") for p in (self.root.parent / top).rglob("*")):
            if path.is_file() and self.began - 0.05 <= (at := path.stat().st_mtime) <= self.real() + 1 and abs(self.offset) > 1:
                os.utime(path, (at + self.offset,) * 2)


class FakeKV:
    """Answers the wrangler command line that sync_sealed_snapshot_kv starts."""

    def __init__(self, chaos):
        self.store, self.chaos, self.fault, self.puts = {}, chaos, None, 0

    def put(self, key, value):
        self.chaos.effect("kv.before_put", key)
        self.store[key] = value
        self.puts += 1
        self.chaos.effect("kv.after_put", key)

    def run(self, cmd, **_kw):
        args = [str(a) for a in cmd]
        args = args[args.index("kv"):]
        done = lambda code, out="", err="": subprocess.CompletedProcess(cmd, code, out, err)
        if self.fault and (bad := self.fault(args)) is not None:
            if isinstance(bad, BaseException):
                raise bad
            return done(1, "", bad)
        if args[1:3] == ["key", "put"]:
            self.put(args[3], Path(args[args.index("--path") + 1]).read_bytes().decode())
            return done(0, "ok")
        if args[1:3] == ["key", "get"]:
            if args[3] not in self.store:
                return done(1, "", "Failed to fetch /values - 404: Not Found")
            return done(0, self.store[args[3]] + "\n")
        if args[1:3] == ["key", "list"]:
            prefix = args[args.index("--prefix") + 1]
            return done(0, json.dumps([{"name": k} for k in sorted(self.store) if k.startswith(prefix)]))
        if args[1:3] == ["bulk", "get"]:
            keys = json.loads(Path(args[3]).read_text("utf-8"))
            return done(0, json.dumps({k: {"value": self.store[k]} for k in keys if k in self.store}))
        if args[1:3] == ["bulk", "put"]:
            for row in json.loads(Path(args[3]).read_text("utf-8")):
                self.put(row["key"], row["value"])
            return done(0, "ok")
        raise AssertionError(f"unexpected wrangler call {args}")

    def current(self):
        """Run id of the published snapshot; fails when the pointer names anything incomplete."""
        if (raw := self.store.get("snapshot:current")) is None:
            return None
        pointer = json.loads(raw)
        seal = self.store[f"snapshot:{pointer['run_id']}:v213:snapshot-seal:v1"]
        digest = lambda text: hashlib.sha256(text.encode()).hexdigest()
        assert digest(seal) == pointer["seal_sha256"], "PUBLISHED_SEAL_MISMATCH"
        for name, row in json.loads(seal)["objects"].items():
            body = self.store.get(f"snapshot:{pointer['run_id']}:{name}", self.store.get("blob:v1:" + row["sha256"]))
            assert body is not None and digest(body) == row["sha256"], f"PUBLISHED_OBJECT_MISSING {name}"
        return pointer["run_id"]


WORKER_TOML = """
main = "src/v213/v342-production-worker.ts"
kv_namespaces = [{ binding = "PUBLIC_CACHE", id = "%s" }]
[triggers]
crons = ["0 2 * * *", "0 10 * * *", "0 18 * * *", "40 * * * *"]
[vars]
V342_SEC_ONLY_MODE = "true"
GENERAL_QA_ENABLED = "false"
FREE_RELAY_ENABLED = "false"
"""


def make_runtime(work, repo=REPO):
    """Copy of scripts and config, so that no module writes into the repository."""
    root = work / "V213Runtime"
    shutil.copytree(repo / "scripts", root / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(repo / "config", root / "config")
    (root / "data/cache").mkdir(parents=True)
    (root / "cloud").mkdir()
    (work / "Cache").mkdir()
    return root


# ---------------------------------------------------------------- publication: cycle, ledgers, KV sync, last good

class Publisher:
    def __init__(self, root, chaos, clock):
        import sync_sealed_snapshot_kv as sync
        import v342_cycle as cycle
        import v342_put_ledger as put_ledger
        import v342_sec_seal as seal
        self.root, self.chaos, self.clock, self.cycle, self.sync, self.ledger, self.seal = root, chaos, clock, cycle, sync, put_ledger, seal
        self.kv = FakeKV(chaos)
        self.real_run = subprocess.run
        subprocess.run = lambda cmd, **kw: self.kv.run(cmd, **kw) if "kv" in cmd else self.real_run(cmd, **kw)
        sync._cli_command = lambda: ["node", "wrangler.js"]
        cycle.real_refresh = lambda _root: None
        cycle.real_macro = lambda _root, **_k: True
        cycle.real_options = lambda _root, **_k: True
        cycle.real_assemble = self.assemble
        self.answer = None  # the time an HTTPS server gives; None = no answer
        cycle._server_time = lambda: self.answer
        seal._REPO = root
        (root / "cloud/wrangler.v342.production.toml").write_text(WORKER_TOML % sync.NS, "utf-8")
        self.serial = 0
        self.state = root.parent / "V342State"

    def assemble(self, _root):
        """The real write_run with a small report: 20 ranks, one option blob, two view models."""
        self.serial += 1
        now = self.now.replace(microsecond=0)
        stamp = self.now.strftime("%Y-%m-%dT%H:%M:%SZ")
        ranks = [{"rank": i, "ticker": f"T{i:02d}", "score": 90 - i, "revenue_yoy": 0.1 + self.serial / 1000} for i in range(1, 21)]
        report = {"schema": "V342_SEC_GROWTH_TOP20_V2", "published": True, "publication_status": "QUALIFIED", "generated_at": stamp,
                  "ranks": ranks, "records": ranks, "universe": [{"ticker": r["ticker"]} for r in ranks],
                  "coverage": {"sec_identity_retrieved_at": stamp, "sec_annual_retrieved_at": stamp}}
        lazy = {"v213:options:v2": json.dumps({"options": {}, "n": self.serial}), "v213:vm:company:v1": json.dumps({"n": self.serial})}
        body = json.dumps(report, sort_keys=True).encode()
        run, _ = self.seal.write_run(report, body, now, lazy, macro=None)
        return run

    def reset(self, keep):
        for path in (self.root / "data", self.state):
            shutil.rmtree(path, ignore_errors=True)
            if (keep / path.name).exists():
                shutil.copytree(keep / path.name, path)

    def save(self, keep):
        shutil.rmtree(keep, ignore_errors=True)
        keep.mkdir(parents=True)
        for path in (self.root / "data", self.state):
            shutil.copytree(path, keep / path.name)

    def enable(self, now):
        self.clock.set(now)
        self.ledger.init(self.ledger.ledger_path(self.root), now)
        self.ledger.enable(self.root, now)

    def second_run(self):
        """A second scheduled run in the middle of the first one: a real second process has its own module state."""
        sync = self.sync
        names = ("ACTIVE_WRITE_BUDGET", "ACTIVE_WRITE_RESERVATION", "ACTIVE_PUT_GATE", "LAST_CALL", "LAST_ERROR")
        mine = {k: getattr(sync, k) for k in names if hasattr(sync, k)}
        argv, streams = sys.argv, (sys.stdout, sys.stderr)
        try:
            sync.ACTIVE_WRITE_BUDGET = sync.ACTIVE_WRITE_RESERVATION = sync.ACTIVE_PUT_GATE = None
            with contextlib.redirect_stdout(out := io.StringIO()), contextlib.redirect_stderr(err := io.StringIO()):
                self.cycle.main(["--runtime-root", str(self.root)])
            return json.loads(out.getvalue())["status"] if out.getvalue() else err.getvalue().strip()
        finally:
            sys.argv, (sys.stdout, sys.stderr) = argv, streams
            for key, value in mine.items():
                setattr(sync, key, value)

    def run(self, now):
        """One scheduled task start: a new process, so module state is fresh."""
        self.now = now
        self.clock.set(now)
        sync = self.sync
        sync.ACTIVE_WRITE_BUDGET = sync.ACTIVE_WRITE_RESERVATION = sync.ACTIVE_PUT_GATE = None
        try:
            with contextlib.redirect_stdout(out := io.StringIO()), contextlib.redirect_stderr(err := io.StringIO()):
                self.cycle.main(["--runtime-root", str(self.root)])
            return json.loads(out.getvalue())["status"] if out.getvalue() else err.getvalue().strip()
        finally:
            if not self.chaos.on:
                self.clock.stamp_files()


def incidents(root, chaos, clock, rng, points, out):
    """Damaged state files, a broken KV, two runs at once and clock jumps: the 17:01 slot publishes again by itself."""
    p = Publisher(root, chaos, clock)
    day = datetime(2026, 12, 23, 1, 1, tzinfo=timezone.utc)
    p.enable(day)
    assert (status := p.run(day)) == "PUBLISHED_READBACK_CONFIRMED", status
    first, keep, kv0 = p.kv.current(), root.parent / "keep-incidents", dict(p.kv.store)
    p.save(keep)
    toml = root / "cloud/wrangler.v342.production.toml"
    toml0 = toml.read_bytes()
    slots = ((9, 1), (9, 40), (17, 1))
    # These stay refused, with the reason in run.log and the last snapshot still served. The two files are the off switch and the
    # KV budget; a publication dated in the future (known gap) blocks the next ones until that day.
    refused = {("file-missing", "V342State/publication-enabled.json"): "V342_PUBLICATION_NOT_ENABLED", ("file-missing", "V342State/put-ledger.json"): "V342_PUT_LEDGER_UNAVAILABLE",
               ("clock", "1"): "V342_CADENCE_PREFLIGHT_REJECTED", ("clock", "3"): "V342_CADENCE_PREFLIGHT_REJECTED"}

    def state_files():
        found = [f for top in (root / "data", p.state) for f in top.rglob("*") if f.is_file() and f.suffix != ".lock"]
        return sorted(f for f in [*found, toml] if "v342-snapshots" not in f.parts or f.parent.name == "v342-snapshots")

    def damage(path, how):
        raw = path.read_bytes()
        path.unlink() if how == "missing" else path.write_bytes({"nul": b"\0" * len(raw), "cut": raw[:len(raw) // 2], "empty": b""}[how])

    def broken_kv(kind, only=None):
        calls = [0]

        def fault(_args):
            calls[0] += 1
            if only and calls[0] != only:
                return None
            return {"down": "fetch failed: ENOTFOUND api.cloudflare.com", "limit": "429 Too Many Requests", "auth": "Authentication error [code: 10000]",
                    "hang": subprocess.TimeoutExpired("wrangler", 60), "html": "<html>502 Bad Gateway</html>"}[kind]
        return fault

    plans = [("file-" + how, path.relative_to(root.parent).as_posix()) for path in state_files() for how in ("missing", "nul", "cut", "empty")]
    plans += [("kv-down", kind) for kind in ("down", "limit", "auth", "hang", "html")]
    plans += [("kv-once", f"{kind}:{call}") for kind in ("down", "limit", "auth", "hang", "html") for call in range(1, 60, 3)]
    plans += [("twice", str(put)) for put in range(1, 19)]
    plans += [("clock", str(days)) for days in (-3, -1, 1, 3)]
    for mode, what in plans if not points else rng.sample(plans, points):
        p.reset(keep)
        p.kv.store, p.kv.fault = dict(kv0), None
        toml.write_bytes(toml0)
        ends, nested, put = [], [], p.kv.put
        if mode.startswith("file-"):
            damage(root.parent / what, mode[5:])
        case = {"area": "incidents", "mode": mode, "at": 0, "where": what}
        try:
            for hour, minute in slots:
                now = day.replace(hour=hour, minute=minute)
                if hour == 9 and minute == 1:
                    if mode == "kv-down":
                        p.kv.fault = broken_kv(what)
                    elif mode == "kv-once":
                        p.kv.fault = broken_kv(what.split(":")[0], int(what.split(":")[1]))
                    elif mode == "clock":
                        now += timedelta(days=int(what))  # no server answers, so nothing stops this run
                    elif mode == "twice":
                        start = p.kv.puts

                        def second(key, value):
                            put(key, value)
                            if p.kv.puts - start == int(what) and not nested:
                                nested.append("")
                                nested[0] = p.second_run()
                        p.kv.put = second
                p.answer = now if mode == "clock" and len(ends) else None
                ends.append(p.run(now))
                p.kv.fault = None
                p.kv.__dict__.pop("put", None)
                assert p.kv.current() is not None, "NOTHING_PUBLISHED"
            log = (root / "data/v342-publication/run.log").read_text("utf-8", "replace").splitlines()
            case["log"] = [x.split("\t", 1)[1] for x in log if "\tcycle\t" in x or "\theal\t" in x][-4:]
            if (mode, what) in refused:
                assert ends[-1].endswith(refused[mode, what]) and refused[mode, what] in log[-1], ends[-1]
            else:
                assert p.kv.current() > first and ends[-1] == "PUBLISHED_READBACK_CONFIRMED", "NEXT_SLOT_" + ends[-1]
            case["ok"] = True
        except (AssertionError, KeyError, ValueError, OSError, subprocess.SubprocessError) as err:
            case.update(ok=False, error=f"{type(err).__name__}: {err}"[:300])
        case.update(end=ends[0] if ends else "", after=ends[1:], nested=nested)
        out.append(case)


# ---------------------------------------------------------------- sources: the whole hourly collector on a broken network

MARK = "CHAOS-GARBAGE"
HTML = f"<!DOCTYPE html><html><body>{MARK} Access denied</body></html>".encode()
FAULTS = {
    "dns": lambda url: urllib.error.URLError(socket.gaierror(11001, "getaddrinfo failed")),
    "refused": lambda url: urllib.error.URLError(ConnectionRefusedError(10061, "refused")),
    "timeout": lambda url: TimeoutError("The read operation timed out"),
    "disconnect": lambda url: http.client.RemoteDisconnected("Remote end closed connection without response"),
    "incomplete": lambda url: http.client.IncompleteRead(b"{", 1000),
    "http429": lambda url: 429,
    "http403": lambda url: 403,
    "http500": lambda url: 500,
    "html": lambda url: HTML,
    "empty": lambda url: b"",
    "bad_gzip": lambda url: gzip.compress(json.dumps({"data": MARK * 50}).encode())[:40],
    "charset": lambda url: json.dumps({"data": [], "note": MARK + " \u53f0\u7063"}, ensure_ascii=False).encode("utf-16"),
    "cut_json": lambda url: b'{"note": "' + MARK.encode() + b'", "data": [{"a": 1}, {"b"',
    "null": lambda url: b"null",
    "list": lambda url: b"[]",
    "object": lambda url: b"{}",
    "error_object": lambda url: json.dumps({"error": MARK, "message": "service unavailable"}).encode(),
}
SEC = {1045810: "NVDA", 320193: "AAPL", 789019: "MSFT", 1318605: "TSLA"}


def sec_body(url):
    """Small but real-shaped SEC answers; None for anything else."""
    if url.endswith("/files/company_tickers.json"):
        return {str(i): {"cik_str": c, "ticker": t, "title": t + " CORP"} for i, (c, t) in enumerate(SEC.items())}
    if url.endswith("/files/company_tickers_exchange.json"):
        return {"fields": ["cik", "name", "ticker", "exchange"], "data": [[c, t + " CORP", t, "Nasdaq"] for c, t in SEC.items()]}
    if match := re.search(r"/companyfacts/CIK(\d{10})\.json", url):
        ends = [("2025-10-01", "2025-12-31"), ("2026-01-01", "2026-03-31"), ("2026-04-01", "2026-06-30"), ("2026-07-01", "2026-09-30")]
        rows = [{"start": a, "end": b, "val": 1000000000 + i, "form": "10-Q", "filed": b[:4] + "-12-01", "fy": 2026, "fp": "Q3", "accn": f"0-{i}"} for i, (a, b) in enumerate(ends)]
        return {"cik": int(match[1]), "entityName": "X", "facts": {"us-gaap": {"Revenues": {"units": {"USD": rows}}}}}
    if match := re.search(r"/submissions/CIK(\d{10})\.json", url):
        return {"cik": match[1], "name": "X CORP", "sic": "3674", "filings": {"recent": {k: [] for k in (
            "accessionNumber", "form", "filingDate", "reportDate", "acceptanceDateTime", "primaryDocument", "items")}}}
    return None


def tw_body(url):
    """One row that every Taiwan exchange feed accepts."""
    if any(host in url for host in ("twse.com.tw", "tpex.org.tw")) and "response=open_data" not in url:
        return [{"Code": "2330", "SecuritiesCompanyCode": "2330", "公司代號": "2330", "Date": "1151220", "發言日期": "1151220", "Name": "台積電",
                 "ClosingPrice": "1000", "Close": "1000", "DispositionPeriod": "115/12/20~116/01/05"}]
    return None


def yahoo_body(url, now):
    """Daily bars and quarterly revenue in Yahoo's shape."""
    if "/v8/finance/chart/" in url:
        first = date(2026, 10, 20)
        days = [d for d in (first + timedelta(days=n) for n in range((now.date() - first).days)) if d.weekday() < 5]
        close = [100.0 + i for i in range(len(days))]
        stamps = [int(datetime(d.year, d.month, d.day, 15, tzinfo=timezone.utc).timestamp()) for d in days]
        quote = {k: close for k in ("open", "high", "low", "close")} | {"volume": [1000000] * len(days)}
        meta = {"currency": "TWD" if ".TW" in url else "USD", "regularMarketPrice": close[-1], "regularMarketTime": stamps[-1], "exchangeTimezoneName": "UTC", "gmtoffset": 0}
        return {"chart": {"result": [{"meta": meta, "timestamp": stamps, "indicators": {"quote": [quote], "adjclose": [{"adjclose": close}]}}], "error": None}}
    if "fundamentals-timeseries" in url:
        rows = [{"asOfDate": e.isoformat(), "currencyCode": "TWD", "periodType": "3M", "reportedValue": {"raw": 1e9 + i}} for i, e in enumerate(quarter_ends(8))]
        return {"timeseries": {"result": [{"meta": {"type": ["quarterlyTotalRevenue"]}, "quarterlyTotalRevenue": rows}], "error": None}}
    return None


def seed_caches(root, now):
    """Last good data of the sources that have no fake feed here."""
    stamp, day, cache = now.strftime("%Y-%m-%dT%H:%M:%SZ"), now.date().isoformat(), root / "data/cache"
    source = {"id": "s", "url": "https://example.com/", "retrieved_at": stamp, "sha256": "0" * 64, "rows": 40}
    identity = [[f"{i:04d}", "TWSE", "TAIWAN", "Taiwan", f"Company {i}", f"公司{i}", "COMMON_STOCK", "TWD", 0, None] for i in range(2300, 2340)]
    files = {
        "public_event_research_latest.json": {"schema": "public-events-r2b-v1", "retrieved_at": stamp, "refresh_status": "PARTIAL", "freshness_status": "NOT_FULLY_VERIFIED",
            "source_status": [], "discovered_candidates": [], "admitted_candidates": [], "unresolved_notices": [],
            "events": [{"symbol": "NVDA", "market": "US", "published_on": day, "source_url": f"https://www.sec.gov/Archives/edgar/data/1045810/{i}.txt",
                        "headline_zh": "SEC 公告（內容待查）", "status": "PRIMARY_METADATA_ONLY", "rights": "PUBLIC_RESEARCH_ONLY"} for i in range(5)]},
        "industry_rotation_latest.json": {"schema_version": 1, "policy_id": "industry-rotation-v1", "generated_at": stamp, "as_of": day, "quarter": "2026 Q3",
            "status": "COMPUTED", "industries": [], "macro_candidates": [{"industry_id": "ai_compute_asic", "rank": 1}], "deep_analyses": {}, "receipts": []},
        "zh_names_latest.json": {"schema": "v213-zh-names-v1", "generated_at": stamp, "sources": [], "stats": {}, "names": {"TAIWAN:2330": ["台積電", "OFFICIAL"]}},
        "price_shards_latest.json": {"schema": "v213-price-shard-v1", "generated_at": stamp, "failed": [], "skipped_optional_feeds": [],
            "shards": {m: {"schema": "v213-price-shard-v1", "market": m, "generated_at": stamp, "sources": [source], "rows": {f"{m[0]}{i}": [10.0, 1.0, day, "USD", 0] for i in range(40)}} for m in ("US", "TAIWAN", "UK")}},
        "identity_shards_latest.json": {"schema": "v213-identity-shard-v2", "generated_at": stamp, "feeds": [{**source, "id": "twse-listed"}], "records": 40, "zh_names": {},
            "symbol_shards": {"2": {"schema": "v213-identity-shard-v2", "kind": "symbol", "bucket": "2", "generated_at": stamp, "feeds": [], "rows": identity}}, "name_shards": {}, "token_shards": {}, "sectors": {}},
        "leopold_13f_t10_latest.json": {"schema_version": 2, "generated_at": stamp, "refresh_status": "COMPLETE", "filing": {"period": "2026-09-30"}, "positions": [{"ticker": "NVDA", "cusip": "67066G104"}]},
        "taifex-options-eod-latest.json": {"schema_version": 1, "status": "OK", "items": [{"contract_code": "TXO", "trade_date": day}]},
        "revenue_consensus_quarterly.json": {"NVDA": [{"symbol": "NVDA", "captured_at": stamp, "currency": "USD", "scope": "CONSOLIDATED", "source_url": "https://example.com/", "quarters": []}]},
        "options_universe.json": {"schema": "v213-options-universe-v1", "generated_at": stamp, "us": ["NVDA"], "sweden": {}, "sources": []},
    }
    for name, body in files.items():
        (cache / name).write_text(json.dumps(body, ensure_ascii=False), "utf-8")


class Answer(io.BytesIO):
    status = code = status_code = 200

    def __init__(self, url, body):
        super().__init__(body)
        self.url, self.headers = url, {"Content-Type": "text/html"}

    def getcode(self):
        return self.status

    def geturl(self):
        return self.url

    def info(self):
        return self.headers

    def getheader(self, name, default=None):
        return self.headers.get(name, default)

    def iter_content(self, chunk_size=65536):
        return iter([self.getvalue()])


class Net:
    """The only network: urllib, curl_cffi and yfinance all end here. fault=None answers SEC and Taiwan, and 404 for the rest."""

    def __init__(self, clock=None):
        self.fault, self.asked, self.clock = None, [], clock
        urllib.request.OpenerDirector.open = lambda _self, request, data=None, timeout=60: self.answer(getattr(request, "full_url", request), timeout)
        socket.create_connection = socket.getaddrinfo = self.no_socket
        session = type("Session", (), {"__init__": lambda *_a, **_k: None, "get": lambda _s, url, **_k: self.curl(url)})
        requests = types.ModuleType("curl_cffi.requests")
        requests.Session, requests.get = session, lambda url, **_k: self.curl(url)
        curl = types.ModuleType("curl_cffi")
        curl.requests = requests
        yahoo = types.ModuleType("yfinance")
        yahoo.download = yahoo.Ticker = lambda *_a, **_k: self.answer("https://query1.finance.yahoo.com/yfinance")
        sys.modules.update({"curl_cffi": curl, "curl_cffi.requests": requests, "yfinance": yahoo})

    def no_socket(self, *_a, **_k):
        raise ConnectionRefusedError(10061, "no real network in this test")

    def answer(self, url, timeout=60):
        self.asked.append(url)
        self.timeout = timeout
        if self.fault is None:
            good = sec_body(url) or tw_body(url) or (yahoo_body(url, datetime.fromtimestamp(time.time(), timezone.utc)) if self.clock else None)
            bad = 404 if good is None else json.dumps(good).encode()
        else:
            bad = self.fault(url)
        if isinstance(bad, int):
            raise urllib.error.HTTPError(url, bad, "chaos", {}, io.BytesIO(HTML))
        if isinstance(bad, BaseException):
            raise bad
        return Answer(url, bad)

    def curl(self, url):
        try:
            return self.answer(url)
        except urllib.error.HTTPError as err:
            reply = Answer(url, HTML)
            reply.status_code = err.code
            return reply


class Hourly:
    """v345_collect.main with its child scripts run in this process."""

    CHILD = {"build_identity_shards.py": lambda m, argv: m._d1(argv[1:]) if argv[:1] == ["--zh-names"] else m.main()}

    def __init__(self, root, clock, net):
        import build_market_quotes_options, build_price_shards, dynamic_pool, global_free_sources, global_universe, v345_collect  # noqa: F401  (loaded now, so that they get the simulated clock)
        self.root, self.clock, self.net, self.collect = root, clock, net, v345_collect
        v345_collect._g = self.child
        self.crashes = []

    def child(self, cmd, _cwd, _timeout, _env):
        script = Path(cmd[2]).name
        module = importlib.import_module(script[:-3])
        self.clock.install()
        old, sys.argv = sys.argv, [str(a) for a in cmd[2:]]
        try:
            return int((self.CHILD.get(script, lambda m, _argv: m.main()))(module, sys.argv[1:]) or 0)
        except SystemExit as err:
            return int(err.code or 0)
        except Exception as err:
            self.crashes.append(f"{script}: {type(err).__name__}: {err}")
            return 1
        finally:
            sys.argv = old

    def run(self, now, *flags):
        self.clock.set(now)
        self.net.asked, self.crashes = [], []
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            try:
                self.collect.main(["--runtime-root", str(self.root), *flags])
            finally:
                self.clock.stamp_files()
        return json.loads(out.getvalue().strip().splitlines()[-1])


def good_items(root):
    """What users see from each source; an outage must not take any of it away."""
    cache = root / "data/cache"
    load = lambda rel: json.loads((cache / rel).read_text("utf-8")) if (cache / rel).is_file() else {}
    inner = lambda rel: load(rel).get("payload") or {}
    return {
        "events": {e["source_url"] for e in load("public_event_research_latest.json").get("events", [])},
        "rotation": {r["industry_id"] for r in load("industry_rotation_latest.json").get("macro_candidates", [])},
        "zh_names": set(load("zh_names_latest.json").get("names", {})),
        "identity": {(r[0], r[1]) for s in load("identity_shards_latest.json").get("symbol_shards", {}).values() for r in s["rows"]},
        "prices": {(m, k) for m, s in load("price_shards_latest.json").get("shards", {}).items() for k in s["rows"]},
        "tw_notices": set(inner("tw_regulatory/latest.json").get("notices", {})),
        "13f": {p.get("cusip") or p.get("ticker") for p in load("leopold_13f_t10_latest.json").get("positions", [])},
        "taifex": {str(i.get("contract_code")) for i in load("taifex-options-eod-latest.json").get("items", [])},
        "consensus": {k for k in load("revenue_consensus_quarterly.json")},
        "options_universe": set(load("options_universe.json").get("us", [])),
        "companyfacts": set(inner("sec_companyfacts/latest.json").get("ciks", {})),
        "sec_filings": {k for k, v in inner("sec_filings/latest.json").get("records", {}).items() if v.get("u")},
        "sec_universe": {k for k, v in inner("sec_universe/latest.json").get("records", {}).items() if v.get("st") not in ("FETCH_FAILED", "NO_SUBMISSIONS")},
        "tw_months": set(inner("nonus_revenue/latest.json").get("tw_months", {})),
    }


def broken_files(base):
    """Data files that a reader cannot use: unparsable, NUL, empty, temporary, or a stored error page."""
    bad = []
    for top in ("V213Runtime/data", "Cache", "V342State"):
        for path in (base / top).rglob("*"):
            if not path.is_file() or path.suffix in (".lock", ".log", ".stamp") or ".sqlite" in path.name or path.name == ".v13_compact_stamp":
                continue
            raw = path.read_bytes()
            if path.suffix == ".tmp" or not raw.strip(b"\0 \r\n"):
                bad.append(f"{path.name}: temporary or empty")
            elif MARK.encode() in raw or raw in (b"null", b"[]", b"{}"):
                bad.append(f"{path.name}: stored garbage")
            elif path.suffix in (".json", ".bin"):
                try:
                    json.loads(raw)
                except ValueError:
                    bad.append(f"{path.name}: not JSON")
    return bad


def sources(root, chaos, clock, rng, points, out, seeds=None):
    net = Net()
    hourly = Hourly(root, clock, net)
    now = datetime(2026, 12, 23, 10, 20, tzinfo=timezone.utc)
    if seeds:
        for path in seeds.iterdir():
            (shutil.copytree if path.is_dir() else shutil.copy2)(path, root / "data/cache" / path.name)
    else:
        seed_caches(root, now)
    hourly.run(now, "--force")
    names = list(FAULTS) if not points else rng.sample(sorted(FAULTS), points)
    for number, name in enumerate(names):
        now += timedelta(days=2)  # every raw download is older than its 24 h limit, so all sources are asked
        if not seeds:
            seed_caches(root, now - timedelta(hours=12))
        before, began = good_items(root), time.perf_counter()
        net.fault = FAULTS[name]
        case = {"area": "sources", "mode": "net", "at": number, "where": name, "end": ""}
        try:
            result = hourly.run(now, "--force")
            case["end"] = {r["collector"]: r["status"] + (":" + str(r["error"]) if r.get("error") else "") for r in result["results"]}
            case["heal"] = result.get("self_heal")
            case["asked"] = len(net.asked)
        except Exception as err:
            case["end"] = "CRASHED " + "".join(traceback.format_exception(err)[-3:])
        case["crashes"] = hourly.crashes
        lost = {k: len(v - good_items(root)[k]) for k, v in before.items()}
        case["lost"] = {k: v for k, v in lost.items() if v}
        case["broken"] = broken_files(root.parent)
        net.fault = None
        try:
            after = hourly.run(now + timedelta(hours=1))
            case["after"] = {r["collector"]: r["status"] for r in after["results"]}
            case["asked_after"] = sorted({u.split("?")[0][:90] for u in net.asked})
        except Exception as err:
            case["after"] = "CRASHED " + "".join(traceback.format_exception(err)[-3:])
        case["seconds"] = round(time.perf_counter() - began, 1)
        case["broken_after"] = broken_files(root.parent)
        case["log"] = (root / "data/v342-publication/run.log").read_text("utf-8").splitlines()[-1]
        case["ok"] = isinstance(case["end"], dict) and isinstance(case["after"], dict) and not (case["lost"] or case["broken"] or case["crashes"])
        out.append(case)


# ---------------------------------------------------------------- pool: dynamic_pool seal on a small market of 24 companies

def quarter_ends(count, last=date(2026, 9, 30)):
    ends = []
    while len(ends) < count:
        ends.append(last)
        last = last.replace(day=1) - timedelta(days=1)
        last = (last.replace(day=1) - timedelta(days=1)).replace(day=1) - timedelta(days=1)
    return ends[::-1]


def seed_pool(root, last_day):
    """24 growing US companies: SEC facts, daily bars, SEC universe and filings records."""
    cache, base = root / "data/cache", root.parent / "Cache/sec_companyfacts"
    bars_dir = cache / "universe_prices/bars"
    for path in (bars_dir, base / "ciks", cache / "sec_universe", cache / "sec_filings"):
        path.mkdir(parents=True, exist_ok=True)
    names = ["NVDA", "MSFT", "AAPL", "AVGO", "MU", "PLTR", *("AB" + chr(65 + i) for i in range(18))]
    records, filings, tickers = {}, {}, {}
    ends = quarter_ends(12)
    for i, name in enumerate(names):
        cik = 1000 + i
        flow = lambda level, growth: [{"start": date(e.year, e.month - 2, 1).isoformat(), "end": e.isoformat(), "val": round(level * growth ** q),
                                       "form": "10-Q", "filed": (e + timedelta(days=35)).isoformat(), "accn": f"{cik}-{q}", "fy": e.year, "fp": "Q3"} for q, e in enumerate(ends)]
        stock = lambda level: [{k: v for k, v in r.items() if k != "start"} for r in flow(level, 1.0)]
        growth = 1.08 + i / 400
        usd = {"Revenues": flow(4e8, growth), "GrossProfit": flow(2e8, growth * 1.005), "OperatingIncomeLoss": flow(1e8, growth * 1.01), "NetIncomeLoss": flow(8e7, growth * 1.01),
               "NetCashProvidedByUsedInOperatingActivities": flow(9e7, growth * 1.01), "PaymentsToAcquirePropertyPlantAndEquipment": flow(1e7, 1.0),
               "CashAndCashEquivalentsAtCarryingValue": stock(1e9), "Assets": stock(5e9), "StockholdersEquity": stock(3e9), "Liabilities": stock(1e9)}
        facts = {"us-gaap": {k: {"units": {"USD": v}} for k, v in usd.items()}, "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": stock(1e8)}}}}
        (base / f"ciks/CIK{cik:010d}.json").write_text(json.dumps({"cik": cik, "entityName": name, "facts": facts}), "utf-8")
        records[f"{cik:010d}"] = {"c": cik, "t": name, "n": f"Company {name}", "s": "3674", "l": None, "st": "OK", "b": "SIC", "h": 0, "sc": 50.0, "sb": "FULL",
                                  "q": ends[-1].isoformat(), "y": 0.4, "stale": False, "u": last_day.isoformat()}
        filings[name] = {"u": last_day.isoformat(), "cik": cik, "k8": []}
        tickers[str(i)] = {"cik_str": cik, "ticker": name, "title": name}
        days = [d for d in (last_day - timedelta(days=n) for n in range(800, -1, -1)) if d.weekday() < 5]
        (bars_dir / f"{name}.json").write_text(json.dumps([[int(d.strftime("%Y%m%d")), 50 + n / 20 + i, 50 + n / 20 + i, 2e6] for n, d in enumerate(days)]), "utf-8")
    stamped = lambda name, payload: write_cache(cache / name / "latest.json", name, payload, datetime(last_day.year, last_day.month, last_day.day, 2, tzinfo=timezone.utc))
    stamped("sec_universe", {"records": records})
    stamped("sec_filings", {"records": filings, "complete": True, "as_of": last_day.isoformat()})
    (base / "company_tickers.json").write_text(json.dumps(tickers), "utf-8")


def write_cache(path, name, payload, at):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    path.write_text(json.dumps({"schema": "V345_OFFSLOT_CACHE_V1", "collector": name, "collected_at": at.strftime("%Y-%m-%dT%H:%M:%SZ"), "max_age_hours": 96.0,
                                "payload_sha256": hashlib.sha256(raw).hexdigest(), "payload": payload}, ensure_ascii=False), "utf-8")


def stored(root):
    """Everything the SEC, Yahoo and Taiwan collectors keep, as sets that may only grow."""
    cache, base = root / "data/cache", root.parent / "Cache"
    load = lambda path: json.loads(path.read_text("utf-8")) if path.is_file() else {}
    got = {k: v for k, v in good_items(root).items() if v}
    got["facts"] = {p.name for p in (base / "sec_companyfacts/ciks").glob("*.json")}
    got["pit_records"] = {p.name for p in (base / "sec_pit").glob("CIK*")}
    got["nonsec"] = {s for p in (cache / "nonsec_fundamentals/shards").glob("*.json") for s in load(p)["symbols"]}
    got["bars"] = {(p.name, b[0]) for p in (cache / "universe_prices/bars").glob("*.json") for b in load(p)} if (cache / "universe_prices/bars").is_dir() else set()
    got["quotes"] = {k for k, v in load(cache / "prices/latest.json").get("symbols", {}).items() if v.get("price_state") == "QUOTED"}
    db = sqlite3.connect(cache / "global_pit.sqlite")
    try:
        assert db.execute("PRAGMA quick_check").fetchone()[0] == "ok", "SQLITE_DAMAGED"
        for table in ("prices_daily", "fundamentals_pit"):
            got[table] = {tuple(r[:3]) for r in db.execute(f"SELECT * FROM {table}")}
    finally:
        db.close()
    return got


def collectors(root, chaos, clock, rng, points, out):
    net = Net(clock)
    hourly = Hourly(root, clock, net)
    now = datetime(2026, 12, 21, 10, 20, tzinfo=timezone.utc)
    seed_caches(root, now)
    config = root / "config/dynamic-pool-v1.json"  # small batches: the write paths are the same
    limits = json.loads(config.read_text("utf-8"))
    limits["candidates"].update(global_fund_batch_per_run=4, global_price_batch_per_run=4, nonsec_backfill_reserve=1)
    config.write_text(json.dumps(limits), "utf-8")
    names = ("sec_companyfacts", "sec_universe", "sec_filings", "universe_prices", "nonsec_fundamentals", "tw_regulatory", "nonus_revenue", "prices_fx", "news_radar")

    def run(at, chosen):
        clock.set(at)
        try:
            return {r["collector"]: r["status"] for r in hourly.collect.run_all(root, collectors=chosen, now=at, force=True)["results"]}
        finally:
            if not chaos.on:
                clock.stamp_files()

    base = run(now, names)
    out.append({"area": "collectors", "mode": "baseline", "at": 0, "where": "", "end": base, "ok": not any(v.startswith("FAILED") for v in base.values())})
    old = hourly.collect._old_payload(root, "nonsec_fundamentals", now)  # companies that the next run will not fetch again
    more = {f"Z{i}.KS": next(iter(old["symbols"].values())) for i in range(50)}
    hourly.collect._write_nonsec_store(root, {**old, "symbols": {**old["symbols"], **more}}, old, now=now, max_age_hours=96.0, source_meta=None)
    keep = root.parent / "keep-collectors"
    shutil.copytree(root / "data", keep / "data")
    shutil.copytree(root.parent / "Cache", keep / "Cache")
    before = stored(root)

    def fresh():
        for source, target in ((keep / "data", root / "data"), (keep / "Cache", root.parent / "Cache")):
            shutil.rmtree(target, ignore_errors=True)
            shutil.copytree(source, target)

    later = now + timedelta(days=2)
    for days in (3, -3):  # one run with a wrong clock, then the clock is right again
        fresh()
        run(later + timedelta(days=days), names)
        case = {"area": "collectors", "mode": "clock", "at": 0, "where": str(days), "end": str(run(later + timedelta(hours=1), names))}
        lost = {k: len(v - stored(root).get(k, set())) for k, v in before.items()}
        case.update(ok=not any(lost.values()), error=f"LOST { {k: v for k, v in lost.items() if v} }")
        out.append(case)
    for name in names:
        for mode, torn in (("kill", b""), ("full", b""), ("deny", b"")):
            fresh()
            chaos.arm(root.parent, 0, mode)
            run(later, (name,))
            total = chaos.disarm()
            for at in pick(rng, total, points or (0 if mode == "kill" else 6)):
                fresh()
                chaos.arm(root.parent, at, mode, torn)
                case = {"area": "collectors", "mode": f"{name}-{mode}", "at": at, "total": total}
                try:
                    case["end"] = str(run(later, (name,)))
                except Killed:
                    case["end"] = "KILLED"
                except Exception as err:
                    case["end"] = "RAISED:" + type(err).__name__
                chaos.disarm()
                clock.stamp_files()
                case["where"] = chaos.where
                try:
                    lost = {k: sorted(map(str, v - stored(root).get(k, set())))[:5] for k, v in before.items()}
                    assert not any(lost.values()), "LOST " + json.dumps({k: v for k, v in lost.items() if v})
                    assert not (bad := [b for b in broken_files(root.parent) if ".tmp" not in b]), f"BROKEN {bad[:5]}"
                    case["after"] = run(later + timedelta(hours=1), (name,))
                    assert not case["after"][name].startswith("FAILED"), "NEXT_RUN_" + case["after"][name]
                    lost = {k: len(v - stored(root).get(k, set())) for k, v in before.items()}
                    assert not any(lost.values()), "LOST_LATER " + json.dumps({k: v for k, v in lost.items() if v})
                    case["ok"] = True
                except Exception as err:
                    case.update(ok=False, error=f"{type(err).__name__}: {err}"[:400])
                out.append(case)


def database_run(root, clock):
    """run(at): two Yahoo collectors with small batches, then the pool, on 24 companies."""
    hourly = Hourly(root, clock, Net(clock))
    seed_caches(root, datetime(2026, 12, 21, 10, 20, tzinfo=timezone.utc))
    seed_pool(root, date(2026, 12, 21))
    config = root / "config/dynamic-pool-v1.json"
    limits = json.loads(config.read_text("utf-8"))
    limits["candidates"].update(global_fund_batch_per_run=4, global_price_batch_per_run=4, nonsec_backfill_reserve=1)
    config.write_text(json.dumps(limits), "utf-8")

    def run(at):
        clock.set(at)
        hourly.crashes = []
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            got = {r["collector"]: r["status"] for r in hourly.collect.run_all(root, collectors=("nonsec_fundamentals", "prices_fx"), now=at, force=True)["results"]}
            got["pool"] = hourly.collect.refresh_dynamic_pool(root, at, runner=hourly.child)
        clock.stamp_files()
        return got

    return hourly, run


def database(root, chaos, clock, rng, points, out):
    """global_pit.sqlite and pit_eval_cache.sqlite locked, damaged or read-only while a whole hourly run needs them."""
    hourly, run = database_run(root, clock)
    now = datetime(2026, 12, 21, 10, 20, tzinfo=timezone.utc)
    run(now)
    paths = {"pit": root / "data/cache/global_pit.sqlite", "eval": root.parent / "fast/pit_eval_cache.sqlite"}
    good = {k: v.read_bytes() for k, v in paths.items()}
    plans = [(which, how) for which in paths for how in ("locked", "nul", "garbage", "cut", "empty", "page", "readonly")]
    for number, (which, how) in enumerate(plans if not points else rng.sample(plans, points)):
        now += timedelta(days=1)
        gc.collect()  # the scripts leave closing to the end of their process
        os.environ["II_FAST_CACHE_DIR"] = str(fast := root.parent / f"fast-{number}")
        fast.mkdir()
        paths["eval"] = fast / "pit_eval_cache.sqlite"
        for key, path in paths.items():
            for tail in ("-wal", "-shm"):
                path.with_name(path.name + tail).unlink(missing_ok=True)
            path.write_bytes(good[key])
        path, raw, holder = paths[which], good[which], None
        if how == "locked":
            holder = sqlite3.connect(path, isolation_level=None)
            holder.execute("BEGIN EXCLUSIVE")
        elif how == "readonly":
            os.chmod(path, 0o444)
        else:
            path.write_bytes({"nul": b"\0" * len(raw), "garbage": rng.randbytes(len(raw)), "cut": raw[:len(raw) // 2], "empty": b"",
                              "page": raw[:4096] + rng.randbytes(8192) + raw[12288:]}[how])
        case = {"area": "database", "mode": which, "at": number, "where": how, "end": ""}
        try:
            case["end"] = {**run(now), "crashes": hourly.crashes}
            if holder:
                holder.execute("ROLLBACK")
                holder.close()
            os.chmod(path, 0o666)
            members = lambda: len(json.loads((root / "data/cache/active_pool.json").read_text("utf-8"))["members"])
            assert members() == 24, "LAST_GOOD_POOL_LOST"
            if which == "pit" and how in ("nul", "garbage", "cut", "page"):
                # this folder is no production install, so nothing is repaired (test_v195_HEAL.py): the last good pool stays and every step says why
                assert [case["end"][k] for k in ("nonsec_fundamentals", "prices_fx", "pool")] == ["FAILED", "FAILED", "FAILED:3"], "DAMAGE_NOT_REPORTED"
                gc.collect()
                path.write_bytes(raw)
            case["after"] = run(now + timedelta(hours=1))
            assert not [v for v in case["after"].values() if v.startswith("FAILED")] and members() == 24, "NEXT_RUN_FAILED"
            case["ok"] = True
        except Exception as err:
            case.update(ok=False, error=f"{type(err).__name__}: {err}"[:200])
            if holder:
                holder.close()
        os.chmod(path, 0o666)
        out.append(case)
    os.environ["II_FAST_CACHE_DIR"] = str(root.parent / "fast")


def configs(root, chaos, clock, rng, points, out):
    """Each configuration file and each input of the pool missing or empty during one hourly run: no crash, the last good pool stays, and the next run works again."""
    hourly, run = database_run(root, clock)
    pool_file = root / "data/cache/active_pool.json"
    files = [pool_file, pool_file.with_name("active_pool_ledger.json")]
    members = lambda: sorted(m["symbol"] for m in json.loads(pool_file.read_text("utf-8"))["members"] if m.get("eligible") is not False)
    run(datetime(2026, 12, 19, 10, 20, tzinfo=timezone.utc))
    want, friday = members(), [f.read_bytes() for f in files]
    now = datetime(2026, 12, 22, 10, 20, tzinfo=timezone.utc)  # a new trading day: the pool is ranked again, not only refreshed
    used = "".join(p.read_text("utf-8") for p in (root / "scripts").glob("*.py"))
    plans = [(path, how) for path in sorted((root / "config").glob("*.json")) if path.name in used for how in ("missing", "empty")]
    data = [root / "data/cache" / name / "latest.json" for name in ("sec_universe", "sec_filings", "nonsec_fundamentals", "prices")] + [root / "data/cache/identity_shards_latest.json"]
    plans += [(path, how) for path in data for how in ("missing", "empty")]
    for number, (path, how) in enumerate(plans if not points else rng.sample(plans, points)):
        for file, body in zip(files, friday):
            file.write_bytes(body)
        raw = path.read_bytes()
        path.unlink() if how == "missing" else path.write_bytes(b"")
        case = {"area": "configs", "mode": how, "at": number, "where": path.name, "end": ""}
        errors = []
        try:
            case["end"] = {**run(now), "crashes": hourly.crashes}
            assert members() == want, f"POOL_CHANGED {len(members())} of {len(want)}"
        except (Exception, SystemExit) as err:
            errors.append(f"{type(err).__name__}: {err}"[:200])
        path.write_bytes(raw)
        try:
            case["after"] = run(now + timedelta(hours=1))["pool"]
            assert case["after"] == "OK" and members() == want, f"NEXT_RUN {len(members())} of {len(want)}"
        except Exception as err:
            errors.append(f"{type(err).__name__}: {err}"[:200])
        case.update(ok=not errors, error=" THEN ".join(errors))
        out.append(case)


def options(root, chaos, clock, rng, points, out):
    """The options step of a publication: network faults, kills and a full disk leave the previous complete file."""
    import build_market_quotes_options as quotes
    import v342_cycle as cycle
    net = Net()
    hourly = Hourly(root, clock, net)
    cycle._run = lambda cmd, cwd, *, seconds, env=None: subprocess.CompletedProcess(cmd, hourly.child(cmd, cwd, seconds, env), "", "")
    target = root / "data/v342-options/market_quotes_options.json"
    now = datetime(2026, 12, 22, 9, 5, tzinfo=timezone.utc)
    real_build = quotes.build

    def document(at):
        quote = lambda s: {"symbol": s, "display": s, "price": 10.0, "currency": "USD"}
        return {"schema": "v213-market-observations-v2", "generated_at": at.strftime("%Y-%m-%dT%H:%M:%SZ"), "quotes": {f"Q{i}": quote(f"Q{i}") for i in range(12)}, "options": {},
                "note": "", "collection": {"underlyings": 12, "unfinished": 0, "deadline_seconds": 1, "chain_health": {}}}

    def step(at):
        clock.set(at)
        with contextlib.redirect_stdout(io.StringIO()):
            return cycle.real_options(root, seconds=600)

    def case(mode, at, total, where, end, ok):
        out.append({"area": "options", "mode": mode, "at": at, "total": total, "where": where, "end": str(end), "ok": ok})

    quotes.build = lambda at, *_a: document(at)
    assert step(now) is True
    good = target.read_bytes()
    later = now + timedelta(hours=8)
    for mode in ("kill", "full", "deny"):
        chaos.arm(root.parent, 0, mode)
        step(later)
        total = chaos.disarm()
        for at in pick(rng, total, points):
            target.write_bytes(good)
            chaos.arm(root.parent, at, mode)
            try:
                end = step(later)
            except Killed:
                end = "KILLED"
            chaos.disarm()
            whole = json.loads(target.read_bytes())["quotes"]
            case(mode, at, total, chaos.where, end, len(whole) == 12 and step(later + timedelta(hours=8)) is True and json.loads(target.read_bytes())["generated_at"] > json.loads(good)["generated_at"])
    quotes.build = real_build
    names = list(FAULTS) if not points else rng.sample(sorted(FAULTS), min(points, 2))
    for name in names:
        target.write_bytes(good)
        net.fault, hourly.crashes = FAULTS[name], []
        end = step(later)
        case("net", 0, None, name, f"{end} {hourly.crashes}", end is False and target.read_bytes() == good and not hourly.crashes)


# ---------------------------------------------------------------- System One: local engines that hang or answer garbage

def engines(root, chaos, clock, rng, points, out):
    """Whatever listens on the local model ports, a decision is an answer of the asked type or the deterministic fallback, in bounded time."""
    import core_primitives as core
    net = Net()
    os.environ.pop("II_S1_CACHE_ONLY", None)
    socket.create_connection = lambda *_a, **_k: contextlib.nullcontext()
    core.hardware_profile = lambda *_a, **_k: {"ram_gb": 64.0, "cpu_cores": 8}
    models = json.dumps({"data": [{"id": "nemotron-3.5-decision"}]}).encode()
    question = {"q": {"type": "choice", "question": "?", "criteria": ("CLEAN", "WARN")}}
    fallback = {"q": {"choice": "CLEAN"}}
    junk = lambda: rng.choice([None, [], {}, "x", 0, -1, 1e400, True, {"q": None}, {"q": []}, {"q": {"choice": "HACKED"}}, {"answers": None}, {"data": 5}, {"data": [None, 1, {"id": 7}]},
                               {"answers": []}, {"answers": {"q": 1}}, {"answers": {"q": {"probabilities": {"CLEAN": "NaN", "WARN": 2}}}},
                               {"answers": {"q": {"probabilities": {"CLEAN": float("nan"), "WARN": 1}}}}, {"answers": {"q": {"probabilities": {"HACKED": 1}}}}])

    def reply(url, kind):
        clock.sleep(rng.choice([0, 0.1]))
        if kind == "hang":
            clock.sleep(net.timeout)
            return TimeoutError("timed out")
        if kind == "probe_garbage" or url.endswith("/v1/systemone"):
            return rng.choice([lambda: json.dumps(junk()).encode(), lambda: b"\xff\xfe" + rng.randbytes(20), lambda: b"", lambda: HTML, lambda: 500, lambda: http.client.IncompleteRead(b""),
                               lambda: b"[" * 100000])()
        return models

    for number in range(points * 20 if points else 400):
        kind = rng.choice(["hang", "probe_garbage", "answer_garbage"])
        net.fault = lambda url: reply(url, kind)
        core._S1_MEMO.clear(), core._S1_BAD.clear(), core._S1_DEC_MEMO.clear()
        core._S1_SPENT[0] = 0.0
        began = time.monotonic()
        case = {"area": "engines", "mode": kind, "at": number, "where": "", "end": ""}
        try:
            got = core.system_one_decide({"n": number}, question, root=root, fallback=fallback)
            case["end"] = got["status"]
            assert got["answers"]["q"]["choice"] in ("CLEAN", "WARN"), got
            assert (spent := time.monotonic() - began) < 60, f"TOOK {spent:.0f} s"
            case["ok"] = True
        except Exception as err:
            case.update(ok=False, error=f"{type(err).__name__}: {err}"[:300])
        out.append(case)
    os.environ["II_S1_CACHE_ONLY"] = "1"


def pool(root, chaos, clock, rng, points, out):
    import dynamic_pool
    cache = root / "data/cache"
    first = date(2026, 12, 18)  # a Friday; the next trading day is the 21st
    seed_pool(root, date(2026, 12, 21))
    keep = root.parent / "keep-pool"
    files = ("active_pool.json", "active_pool_ledger.json")
    read = lambda name: json.loads((cache / name).read_text("utf-8"))

    def seal(now):
        clock.set(now)
        return dynamic_pool.seal_job(root, now)

    seal(datetime(2026, 12, 19, 2, 20, tzinfo=timezone.utc))
    assert read(files[0])["asof"] == first.isoformat() and len(read(files[0])["members"]) == 24
    keep.mkdir()
    for name in files:
        shutil.copy2(cache / name, keep / name)

    def fresh():
        for name in files:
            shutil.copy2(keep / name, cache / name)
        shutil.rmtree(root.parent / "fast", ignore_errors=True)

    now = datetime(2026, 12, 22, 2, 20, tzinfo=timezone.utc)
    for mode, torn in (("kill", b""), ("kill", b"\0" * 64), ("full", b""), ("deny", b"")):
        fresh()
        chaos.arm(root.parent, 0, mode)
        seal(now)
        total = chaos.disarm()
        want = read(files[0])
        for at in pick(rng, total, points):
            fresh()
            chaos.arm(root.parent, at, mode, torn)
            try:
                seal(now)
                end = "OK"
            except Killed:
                end = "KILLED"
            except Exception as err:
                end = "RAISED:" + type(err).__name__
            chaos.disarm()
            case = {"area": "pool", "mode": mode + ("+nul" if torn else ""), "at": at, "total": total, "where": chaos.where, "end": end}
            try:
                assert len(read(files[0])["members"]) == 24, f"POOL_SHRANK {len(read(files[0])['members'])}"
                assert first.isoformat() in read(files[1])["days"], "LEDGER_HISTORY_LOST"
                seal(now + timedelta(hours=1))
                got = read(files[0])
                assert got["asof"] == want["asof"] and [m["symbol"] for m in got["global_top20"]] == [m["symbol"] for m in want["global_top20"]], "NEXT_RUN_DIFFERS"
                case["ok"] = True
            except (AssertionError, KeyError, ValueError, OSError) as err:
                case.update(ok=False, error=f"{type(err).__name__}: {err}")
            out.append(case)
    for path in (cache / "sec_universe/latest.json", root / "config/corporate-actions-v1.json"):  # every company would fail at once
        fresh()
        raw = path.read_bytes()
        path.write_bytes(b"\0" * len(raw))
        clock.set(now)
        argv, sys.argv = sys.argv, ["dynamic_pool.py", "seal", "--root", str(root)]
        try:
            dynamic_pool.main()
            end = "OK"
        except ValueError:
            end = (root / "data/v342-publication/run.log").read_text("utf-8").splitlines()[-1].split("\t", 1)[1]
        sys.argv = argv
        kept = len(read(files[0])["members"])
        path.write_bytes(raw)
        seal(now + timedelta(hours=1))
        out.append({"area": "pool", "mode": "input-nul", "at": 0, "where": path.name, "end": end, "ok": (end.startswith("pool\tFAILED\tValueError:POOL_INPUT_DAMAGED:"), kept, read(files[0])["asof"]) == (True, 24, "2026-12-21")})


def pick(rng, total, points):
    return list(range(1, total + 1)) if not points or points >= total else sorted(rng.sample(range(1, total + 1), points))


def publication(root, chaos, clock, rng, points, out):
    p = Publisher(root, chaos, clock)
    day = datetime(2026, 12, 23, 1, 1, tzinfo=timezone.utc)
    p.enable(day)
    assert (status := p.run(day)) == "PUBLISHED_READBACK_CONFIRMED", status
    first = p.kv.current()
    keep = root.parent / "keep-pub"
    p.save(keep)
    kv0 = dict(p.kv.store)

    def fresh():
        p.reset(keep)
        p.kv.store = dict(kv0)

    fresh()
    chaos.arm(root.parent, 0)
    status = p.run(day.replace(hour=9))
    total = chaos.disarm()
    assert status == "PUBLISHED_READBACK_CONFIRMED", status
    for mode, torn in (("kill", b""), ("kill", b"\0" * 64), ("full", b"")):
        for at in pick(rng, total, points or (0 if (mode, torn) == ("kill", b"") else 40)):
            fresh()
            chaos.arm(root.parent, at, mode, torn)
            try:
                end = p.run(day.replace(hour=9))
            except Killed:
                end = "KILLED"
            except Exception as err:
                end = "RAISED:" + type(err).__name__
            chaos.disarm()
            clock.stamp_files()
            log = (root / "data/v342-publication/run.log").read_text("utf-8").splitlines()
            case = {"log": log[-1], "total": total, "area": "sync", "mode": mode + ("+nul" if torn else ""), "at": at, "where": chaos.where, "end": end}
            try:
                assert p.kv.current() is not None
                after = [p.run(day.replace(hour=h, minute=m)) for h, m in ((9, 40), (17, 1))]
                case["after"] = after
                assert p.kv.current() > first, "NEXT_SLOT_DID_NOT_PUBLISH"
                assert after[-1] == "PUBLISHED_READBACK_CONFIRMED", "NEXT_SLOT_" + after[-1]
                log = (root / "data/v342-publication/run.log").read_text("utf-8").splitlines()
                assert [x for x in log if "\tcycle\t" in x][-1].split("\t")[2:4] == ["OK", "PUBLISHED_READBACK_CONFIRMED"], "RUN_LOG"
                case["ok"] = True
            except (AssertionError, KeyError, ValueError, OSError) as err:
                case.update(ok=False, error=f"{type(err).__name__}: {err}")
            out.append(case)


SCENARIOS = {"publication": publication, "incidents": incidents, "sources": sources, "collectors": collectors, "options": options, "database": database, "configs": configs, "pool": pool, "engines": engines}


def child(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=20261223)
    parser.add_argument("--points", type=int, default=0)
    parser.add_argument("--only", default=",".join(SCENARIOS))
    parser.add_argument("--hang", type=float, default=3600)
    parser.add_argument("--seeds", type=Path)
    parser.add_argument("--repo", type=Path, default=REPO)
    args = parser.parse_args(argv)
    work = args.work.resolve()
    root = make_runtime(work, args.repo)
    os.environ.update(LOCALAPPDATA=str(work / "local"), II_FAST_CACHE_DIR=str(work / "fast"), II_S1_CACHE_ONLY="1",
                      SEC_CONTACT_EMAIL="chaos@example.com", PYTHONUTF8="1")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root / "scripts"))
    chaos, clock, out = Chaos(), Clock(root), []
    faulthandler.dump_traceback_later(args.hang, exit=True)
    for name in args.only.split(","):
        began = time.perf_counter()
        SCENARIOS[name](root, chaos, clock, random.Random(f"{args.seed}:{name}"), args.points, out, **({"seeds": args.seeds} if name == "sources" else {}))
        print(f"{name} seconds={time.perf_counter() - began:.1f}", file=sys.stderr)
        (work / "result.json").write_text(json.dumps(out, indent=1), "utf-8")


# ---------------------------------------------------------------- pytest

def chaos_cases(tmp_path, *argv):
    done = subprocess.run([sys.executable, "-B", __file__, "--work", str(tmp_path), *argv], capture_output=True, encoding="utf-8", errors="replace", timeout=900)
    assert done.returncode == 0, done.stderr[-3000:]
    cases = json.loads((tmp_path / "result.json").read_text("utf-8"))
    assert cases and not [c for c in cases if not c["ok"]], json.dumps([c for c in cases if not c["ok"]], ensure_ascii=False)[:3000]


@pytest.mark.parametrize("scenario, points", [("publication", 1), ("incidents", 4), ("pool", 1), ("sources", 1), ("options", 2), ("engines", 2)])
def test_last_good_data_survives_and_the_next_run_recovers(tmp_path, scenario, points):
    """A small random part of every scenario; "collectors", "configs" and "database" need minutes, so they are only in the full run."""
    chaos_cases(tmp_path, "--only", scenario, "--points", str(points))


GARBAGE = [HTML, b"", b"null", b"[]", b"{}", b'{"error": "x"}', b'{"data": [{"a"', b"\x1f\x8b\x08\x00", '{"data": []}'.encode("utf-16"), b'"text"', b"7"]


@pytest.mark.parametrize("answer", GARBAGE)
def test_an_error_page_never_replaces_the_sec_ticker_list(tmp_path, answer):
    sys.path.insert(0, str(REPO / "scripts"))
    import v345_collect as collect
    now, target = datetime.now(timezone.utc), tmp_path / "company_tickers.json"
    for keep_old in (False, True):
        with pytest.raises(ValueError):
            collect._Q(target, "https://www.sec.gov/files/company_tickers.json", lambda _url: answer, now, a=keep_old)
        assert not target.exists()
    good = json.dumps(sec_body("/files/company_tickers.json")).encode()
    assert collect._Q(target, "u", lambda _url: good, now) and target.read_bytes() == good
    os.utime(target, (now.timestamp() - 90000,) * 2)
    assert collect._Q(target, "u", lambda _url: answer, now, a=True) and target.read_bytes() == good


@pytest.mark.parametrize("answer", GARBAGE[:-2])
def test_an_error_page_is_not_cached_for_six_hours(tmp_path, answer):
    sys.path.insert(0, str(REPO / "scripts"))
    import global_free_sources as free
    good, bodies = json.dumps(tw_body("https://openapi.twse.com.tw/")).encode(), [answer]
    source = "tw_regulatory"
    key = next(iter(free.SRC[source]["urls"]))
    with contextlib.suppress(Exception):
        free._i(source, lambda _url: bodies[0], tmp_path, key)
    bodies[0] = good
    assert free._i(source, lambda _url: bodies[0], tmp_path, key) == good and len(list(tmp_path.iterdir())) == 1


@pytest.mark.parametrize("hours", [-72, -8, -0.2, 8, 72])
def test_a_wrong_clock_does_not_hide_collected_data(tmp_path, hours):
    sys.path.insert(0, str(REPO / "scripts"))
    import v345_collect as collect
    now = datetime.now(timezone.utc)
    collect.write_stamped_cache(tmp_path, "sec_filings", {"records": {"NVDA": 1}}, now=now - timedelta(hours=hours))
    assert collect._old_payload(tmp_path, "sec_filings", now) == {"records": {"NVDA": 1}}
    assert (collect.load_fresh_cache(tmp_path, "sec_filings", now) is None) == (hours < -0.1 or hours > 71)  # but it is not fresh


def test_a_read_refused_once_is_not_missing_data(tmp_path, monkeypatch):
    sys.path.insert(0, str(REPO / "scripts"))
    import build_price_shards
    import core_primitives as core
    (tmp_path / "NVDA.json").write_text("[[20261221, 1.0]]", "utf-8")
    real, refused = Path.read_bytes, []

    def read_bytes(path):
        if len(refused) < 3:
            refused.append(path)
            raise PermissionError(13, "used by another process")
        return real(path)

    monkeypatch.setattr(Path, "read_bytes", read_bytes)
    assert core.safe_read_json(tmp_path / "NVDA.json") == [[20261221, 1.0]]
    refused.clear()
    assert core.rjson(tmp_path / "NVDA.json") == [[20261221, 1.0]]
    refused.clear()
    assert build_price_shards.load_bars(tmp_path, "NVDA") == [[20261221, 1.0]]


if __name__ == "__main__":
    child(sys.argv[1:])
