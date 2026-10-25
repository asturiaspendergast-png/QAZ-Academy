# Validation report — Vera Codex 0.1.0

Date: 2026-10-20

## Automated checks

- Python byte-compilation: `python -m compileall -q veracodex tests` — passed.
- Standard-library unit suite: `python -W error::ResourceWarning -m unittest discover -s tests -v` — **12 tests passed**.
- Package build/install smoke test: built and installed to an isolated target with `pip install --no-deps --no-build-isolation`; imported the installed package and created the 12-entry spell registry — passed.
- Installed module CLI smoke test: initialized a fresh, isolated SQLite store using `python -m veracodex ... init` — passed.

## End-to-end local CLI smoke test

Using a temporary home directory, the following worked in sequence: initialize through first memory creation; ingest an allow-listed UTF-8 text file; repeat ingestion and confirm it is idempotent; search and inspect ranked-term explanations; run a Möbius cycle; inspect the mana ledger and continuity status; audit content hashes and SQLite integrity; list registered spells; export JSON; and create a consistent SQLite backup.

The ingestion test directory included hidden paths and a `.env` file. The ingester recorded those paths as skipped and ingested only the allow-listed text document. The resulting audit reported `integrity_check: ok` and no content-hash mismatches or foreign-key errors.

## Tested boundaries

The runtime depends only on the Python standard library. Tests ran under Python 3.13.5 in this environment; the declared minimum is Python 3.10, but this run does not independently certify every supported Python version or operating system.

Lexical retrieval is intentionally not represented as semantic or embedding search. The Möbius loop is a persistent orientation/revalidation control-flow pattern, not a geometric simulation or claim of cognition. Mana time and compute fields are estimates/guardrails, not hardware energy telemetry.
