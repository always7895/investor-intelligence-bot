# Changelog

Source history lives in Git (`git log`). Acceptance ledger: [STATUS](state/STATUS.md).

## v18.0.0

- **v18.0.0 (2026-12-21)**: data perfection. Official TWSE/TPEx daily close batch sync (common/ETF only, no warrants); dated `price_shards -> global_pit` backfill (`INSERT OR IGNORE`, `volume=NULL` halt/ADV-safe, US gated by shard `generated_at >= 21:00 UTC`, skips undated Nasdaq Stockholm/LSE feeds, UK dotted TIDMs + CA/HK `REVIEW_REQUIRED` aligned); Tier-0 price priority queue; idempotent future `filed_date` clamp (`T95`); per-source multi-market `ma` in `_aux_digest` & UX; `SNDK` listing-month copy (`regular_way_start`, `0<=days<730`); `-0.0` cleanup; System One PIT freshness gate (`PF-52..55`).

- **v17.1.1 (2026-12-21)**: hotfix. Identity shards keep `source: EN` names and merge verified `config/company-zh-names-v1.json` entries, so the 7 Korean small caps (e.g. `484120.KQ` Dowooinsys) show their own English name in the radar instead of Hangul; publication `aux_digest` also tracks radar/Top20 display names, the bottleneck set and the TAIFEX EOD body, so those changes publish as `CHANGED` instead of waiting for the 6 h heartbeat (timestamps stay excluded). PF-51.
- **v17.1.0 (2026-12-21)**: MOPS 12-sector quarterly coverage (bank/FHC/securities/insurance/other, mixed EN keys); TAIFEX 36 static fallback contracts (32 stocks/ETFs + 4 index/gold) + live `stockLists` dynamic sync (served dynamically from sealed `taifex-eod` blob), no standard/adjusted contract mixing and blob-budget trim keeping all 4 index/gold options; zero-stale caches (CISION 30d, Leopold 13F T10 at runtime); dynamic bottleneck auto-expansion; optional EDINET/OpenDART collectors; Korean readable names; closes Opus v17.0.0 MINOR-1/2/3; `PF-47..50` & SymPy `T94`.
- **v17.0.0 (2026-12-21)**: 3x3 blinded doc ablation & mechanized lints; 110x-160x Worker `sealMemo` isolate cache & Python XBRL/SQLite/System One hot-path speedups; Taiwan `-KY`/HTML-entity/official name hygiene; 245KB priority price sharding, SQLite PIT price fallback & shared Yahoo 429 circuit breaker; 9 Serenity counterexamples + 7 Py/TS parity fixes; `PF-33..46` & SymPy `T83..T93`; local System One workflow integration.
- **v16.1.0 .. v3.4.2**: `git show 12577def:CHANGELOG.md` / `git show 9d59b0b6:CHANGELOG.md`.
