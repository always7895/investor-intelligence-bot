# AGENTS.md

- Reply in Traditional Chinese (zh-TW). No Production/KV/release mutation without current-session operator authorization.
- Forbidden to edit: `cloud/src/qa.ts`, `cloud/src/v213/activation-v2.ts`, `config/v213-r75-publication-mode-v1.json`, `docs/research/*.md`.
- Checks (`$env:PYTHONDONTWRITEBYTECODE='1'`): `python -B scripts/security_check.py`, `python -B scripts/documentation_structure_gate.py`, `python -B -m pytest -q -p no:cacheprovider`, and in `cloud/`: `npx tsc -p tsconfig.json --noEmit` & `npx vitest run`.
