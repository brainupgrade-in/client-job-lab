# Spec: Weekly support ticket report

Input:
- `uv run report.py <tickets.json> <WEEK_START>`
- Example: `uv run report.py data/tagged_sample.json 2026-12-07`
- `<tickets.json>`: JSON array export (see `data/tagged_sample.json`); fields include `id`, `created` (UTC ISO-8601), `tag`, `priority`, `needs_review`.
- `<WEEK_START>`: Monday date `YYYY-MM-DD` (UTC). Report week = Monday 00:00:00 through Sunday 23:59:59 UTC. If `<WEEK_START>` is not a Monday, exit with a clear error.

Output:
- Write `output/report-<WEEK_START>.csv` (e.g. `output/report-2026-12-07.csv`).
- CSV columns: `tag,low,medium,high,urgent,total`.
- One row per tag in this exact order: `billing, delivery, account, product, other`, then a final `TOTAL` row.
- Include every tag row even when all counts are 0 (stable weekly layout).
- Print urgent ticket IDs for the report week to stdout, after the table/output.
- Print the count of tickets in the report week that need human review (`needs_review` is true).

Done when:
- `uv run pytest -q` passes (client checks in `tests/test_client_checks.py`).
- Required API in `report.py`: `build_report(tickets, week_start)` and `write_csv(rows, path)`.

Out of scope:
- Emailing the report, charts, or changing how tickets are tagged.
- Adding packages (stdlib only) or changing `tests/test_client_checks.py`.
- Renaming/reformatting unrelated code.

Open question (not answered by client):
- If a ticket has an unknown tag/priority, should it error or be counted under `other`/ignored? (Sample data has no unknowns; follow tests if they define it.)
