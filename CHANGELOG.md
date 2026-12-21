# Changelog

Source history lives in Git (`git log`). Acceptance ledger: [STATUS](state/STATUS.md).

- **v17.1.0 (2026-12-21)**: MOPS 12-sector quarterly coverage (bank/FHC/securities/insurance/other, mixed EN keys); TAIFEX 36 static fallback contracts (32 stocks/ETFs + 4 index/gold) + live `stockLists` dynamic sync (served dynamically from sealed `taifex-eod` blob), no standard/adjusted contract mixing and blob-budget trim keeping all 4 index/gold options; zero-stale caches (CISION 30d, Leopold 13F T10 at runtime); dynamic bottleneck auto-expansion; optional EDINET/OpenDART collectors; Korean readable names; closes Opus v17.0.0 MINOR-1/2/3; `PF-47..50` & SymPy `T94`.
- **v17.0.0 (2026-12-21)**: 3x3 blinded doc ablation & mechanized lints; 110x-160x Worker `sealMemo` isolate cache & Python XBRL/SQLite/System One hot-path speedups; Taiwan `-KY`/HTML-entity/official name hygiene; 245KB priority price sharding, SQLite PIT price fallback & shared Yahoo 429 circuit breaker; 9 Serenity counterexamples + 7 Py/TS parity fixes; `PF-33..46` & SymPy `T83..T93`; local System One workflow integration.
- **v16.1.0 .. v3.4.2**: `git show 12577def:CHANGELOG.md` / `git show 9d59b0b6:CHANGELOG.md`.
