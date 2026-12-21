# Public Options Provider Rights Review

_Last reviewed: 2026-12-21 (`v17.1.0`)_

v17.1.0: the TAIFEX underlying list is synced from TAIFEX's official public `stockLists` page (public open data, same TAIFEX open-data terms as dataset 11320); it only names contracts and grants no quote redistribution beyond the admitted EOD scope.

Provider-admission record for [STATUS](../state/STATUS.md). Public web visibility never grants scraping or redistribution rights. Admitted delayed/EOD scopes (Yahoo US, Nasdaq US/Nordic `.ST`, TAIFEX dataset 11320) and disabled venues are enforced by `scripts/public_options_provider_gate.py` & `config/public-options-provider-candidates.json`.

Pinned operator decisions: `OPERATOR-DECISION-OPTIONS-DISPLAY-ALL-20261013`, `OPERATOR-DECISION-OPTIONS-NORDIC-DISPLAY-20261017`, `OPERATOR-DECISION-V18-BOUNDARY-ITEMS-A1-A4-C1-C3-20261019`, `OPERATOR-DECISION-V35-RESTORE-SCOPE-20261126`.
