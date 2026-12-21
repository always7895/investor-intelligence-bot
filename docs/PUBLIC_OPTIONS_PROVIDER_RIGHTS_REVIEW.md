# Public options provider rights review

_Last reviewed: 2026-12-21 (`v16.1.0`)_

Provider-admission record for the shared public LINE Bot ([STATUS](../state/STATUS.md)). Public web visibility never grants scraping, redistribution, or republication rights.

- **Delayed option cards only (`operator_accepted_unlicensed`)**: Yahoo Finance option chains, Nasdaq Nordic (`SE`/`SEK`), and Nasdaq US fallback (`api.nasdaq.com`) run in `01/09/17Z` slots and opt-in Worker lookup (`V342_GLOBAL_LIVE_ENABLED`, `<= 12h` max age, `0` KV writes) for non-executable public quote observation only.
- **TAIFEX dataset 11320**: Free daily EOD settlement observations ([TAIFEX underlyings](../config/taifex-stock-option-underlyings-v1.json)); all non-admitted venues in `config/public-options-provider-candidates.json` and all broker/private feeds remain disabled.

## Recorded operator decisions

`OPERATOR-DECISION-OPTIONS-DISPLAY-ALL-20261013`, `OPERATOR-DECISION-OPTIONS-NORDIC-DISPLAY-20261017`, `OPERATOR-DECISION-V18-BOUNDARY-ITEMS-A1-A4-C1-C3-20261019`, `OPERATOR-DECISION-V35-RESTORE-SCOPE-20261126` (pinned in `scripts/public_options_provider_gate.py`; none claims redistribution rights).
