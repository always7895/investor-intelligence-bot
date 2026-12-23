# Changelog

Source history lives in Git (`git log`). Acceptance ledger: [STATUS](state/STATUS.md).

## v19.4.0

- **v19.4.0 (2026-12-23)**: CE-1 11-cliff ramp smoothing (zero Top20/Top30/Radar drift, flags at weight >= 0.5) & TS 5-ramp sync; 3-place `invested_capital` cash+STI (avoiding double deduction), 2-place FPI `ni_basis`/4x Sloan alignment, and `_xs`/`q[s]` subunit currency self-invalidation; fixes closed-session `parseChart` null-bar 1-day stale quotes, last-in-week weekly options expiry (Py+TS), options card bold heading hierarchy & commas, sealed global card pill/long-ticker button, `global_deep` fallback names & KR English `longName`; macro rotation 70% coverage, `TW_REVENUE_PARTIAL`, `config_sha256` code hash & ASCII `run.log` alerts; CE-5 deletion (`claim 86400s`), dead EDINET/OpenDART retirement, `PF-71` & `ii-standby` API signature contract lock.

## v19.3.0

- **v19.3.0 (2026-12-23)**: blinded 3x3 doc ablation (Task R 9/9 positive control + Task P 6 runs) prunes dead code-restating prose to Condition B with anti-bloat caps & 4 doc contract tests (F1..F6); retires ~13 KB dead potential/order ranking; world-class LINE Flex typography & `#1D4ED8` tap affordance (`詳情 ›`) with 3-level <=12 KB radar guard; fixes TW monthly revenue (`P0-1`), local `sec_pit` Q4 supplement (`P0-2`), CSP/Collar liquidity + >40% Bid (`P1-2`), 2x IV cache, 2x-3x `global_universe` speedups, CE-2..CE-9, tail-trimmed >100 KB macro seal & global Top20 zh names; `PF-67..70` & real-code SymPy `T102..T107`.

## v19.2.1

- **v19.2.1 (2026-12-23)**: US options honour holidays and 13:00 ET early closes.

## v19.2.0

- **v19.2.0 (2026-12-23)**: fixes from six deep audits. Quiesce/install also stop the collector and restore it on rollback; operation lock is `Global\` + `Local\`; KV `capture` refuses over 16 keys. Paired positive/negative tests now guard past incidents, including flushed installs, Nasdaq `AS OF` dates and the TAIFEX 14-day window.

## v19.1.0

- **v19.1.0 (2026-12-22, not yet live)**: scoring: tiny-base YoY clamp, `OI==GP` quarters dropped, 3% AR/inventory gate, CapEx tag merge, twin SIC adoption, Form 25 ignored if trading goes on; data: stale Nasdaq `asof` rejected, 3 capped close retries, TWSE CSV first, TSX `CCO` back, small ex-rights match on the ex-date only; KV calibration from real keys, NUL System One cache rebuilds. `PF-62..63`.

## v19.0.0

- **v19.0.0 (2026-12-22)**: (1) fundamentals: Sloan/FCF operands share one fiscal period, H2-filed-as-Q4 and wrong-unit assets isolated, convertible conversion is dilution neutral, known goodwill/intangibles growth <=3% of prior revenue is not M&A; (2) scoring: continuous cyclical-peak penalty, bounded hardware resonance bonus (weight not return-backtested), engine risk flags reach the pool, biotech stays out of the bottleneck list; (3) prices: unfinished-session bars blocked on all three paths, volume-less rows self-correct, warrants trimmed first, Sydney/Auckland session dates, 1.05/1.11 splits accepted; (4) System One: `0/1/2/N` auto-detect, 20 s budget, one-timeout breaker, cache-only publication, disagreement -> `REVIEW_NEEDED`; (5) power loss: flushed installs, all-NUL state self-heals, Contain never undone, logon trigger; (6) KV: 30-day run keys, online calibration, compare-and-set pointer; (7) Bootstrap: 64-bit Python 3.12/Node 20 checks fail with exit 1; (8) LINE list rows, industry buckets, TAIFEX nearest weekly + monthly. `PF-56..61` & SymPy `T96..T101`.

## v18.0.0

- **v18.0.0 (2026-12-21)**: data perfection. Official TWSE/TPEx daily close batch sync (common/ETF only, no warrants); dated `price_shards -> global_pit` backfill (`INSERT OR IGNORE`, `volume=NULL` halt/ADV-safe, US gated by shard `generated_at >= 21:00 UTC`, skips undated Nasdaq Stockholm/LSE feeds, UK dotted TIDMs + CA/HK `REVIEW_REQUIRED` aligned); Tier-0 price priority queue; idempotent future `filed_date` clamp (`T95`); per-source multi-market `ma` in `_aux_digest` & UX; `SNDK` listing-month copy (`regular_way_start`, `0<=days<730`); `-0.0` cleanup; System One PIT freshness gate (`PF-52..55`).

- **v17.1.1 (2026-12-21)**: hotfix. Identity shards keep `source: EN` names and merge verified `config/company-zh-names-v1.json` entries, so the 7 Korean small caps (e.g. `484120.KQ` Dowooinsys) show their own English name in the radar instead of Hangul; publication `aux_digest` also tracks radar/Top20 display names, the bottleneck set and the TAIFEX EOD body, so those changes publish as `CHANGED` instead of waiting for the 6 h heartbeat (timestamps stay excluded). PF-51.
- **v17.1.0 (2026-12-21)**: MOPS 12-sector quarterly coverage (bank/FHC/securities/insurance/other, mixed EN keys); TAIFEX 36 static fallback contracts (32 stocks/ETFs + 4 index/gold) + live `stockLists` dynamic sync (served dynamically from sealed `taifex-eod` blob), no standard/adjusted contract mixing and blob-budget trim keeping all 4 index/gold options; zero-stale caches (CISION 30d, Leopold 13F T10 at runtime); dynamic bottleneck auto-expansion; optional EDINET/OpenDART collectors; Korean readable names; closes Opus v17.0.0 MINOR-1/2/3; `PF-47..50` & SymPy `T94`.
- **v17.0.0 (2026-12-21)**: 3x3 blinded doc ablation & mechanized lints; 110x-160x Worker `sealMemo` isolate cache & Python XBRL/SQLite/System One hot-path speedups; Taiwan `-KY`/HTML-entity/official name hygiene; 245KB priority price sharding, SQLite PIT price fallback & shared Yahoo 429 circuit breaker; 9 Serenity counterexamples + 7 Py/TS parity fixes; `PF-33..46` & SymPy `T83..T93`; local System One workflow integration.
- **v16.1.0 .. v3.4.2**: `git show 12577def:CHANGELOG.md` / `git show 9d59b0b6:CHANGELOG.md`.
