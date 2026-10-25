# Vera Codex — Möbius Memory Engine

**An original, local-first memory engine for the Vera Bishop project.** It takes the engineering analogies in section 2.2 of the Vera development blueprint seriously: a spell is a declared software operation; the spellbook is a versioned capability registry; mana is a visible, bounded resource budget; and wards are permission and precondition checks. The implementation uses ordinary Python and SQLite beneath those names.

This is a fresh implementation, not a fork or drop-in replacement for the supplied MemPalace repository. It does not reuse that repository's source code, assets, internal wing/room/drawer taxonomy, semantic model, or backend adapters. Instead, it preserves the high-level goal of local persistence and recall while using typed memory records, provenance, relation links, versioned operations, explicit budgets, and a persistent Möbius-style review cycle.

## Design goals

- **Keep the original record.** Memory content is stored verbatim. Search results annotate matches; retrieval does not rewrite, summarize, or promote the content to a verified fact.
- **Preserve provenance.** Every record carries a source label, verification state, confidence, scope, sensitivity, evidence references, timestamps, tags, optional expiry/review dates, metadata, and a revision number.
- **Represent different kinds of memory.** The default categories are working, episodic, semantic, procedural, spatial, project, preference, source, and conflict. They are typed records, not imaginary buildings or rooms.
- **Keep relationships explicit.** A record can be related to, support, contradict, derive from, or supersede another record. Contradictory records are shown together; the engine never silently picks a winner.
- **Persist continuity between cycles.** The Möbius engine saves cycle count, starting/next orientation, cursor, query hash, result IDs, review IDs, and a per-cycle history. Restarting the CLI does not reset that state.
- **Bound operations.** Every registered spell declares its permission, required inputs, preconditions, and mana estimator. The spellbook checks permission and the mana budget before invoking a handler.
- **Stay local and portable.** Python's standard library only; SQLite stores the corpus. No account, network connection, embedding download, API key, or model hub is required.
- **Keep sensitive operations visible.** Permanent deletion requires `--confirm`; an export excludes `restricted` records unless `--include-restricted` is explicit; database files are created with restrictive permissions when the operating system permits it.

## Quick start

Requires Python 3.10 or newer. There are no third-party runtime dependencies.

```bash
# Run from the project folder.
python -m veracodex init

# Store an unverified project note without implying that it is a fact.
python -m veracodex inscribe \
  --kind project \
  --source "user note" \
  --verification user_stated \
  --scope "vera-bishop" \
  --tag memory --tag mobius \
  --content "Vera should retain the prior cycle state instead of restarting from zero."

# Search the local corpus.
python -m veracodex recall "prior cycle state" --limit 5

# Optionally ingest a documentation tree as verbatim source memories.
python -m veracodex ingest ./docs --scope "vera-bishop" --kind source --tag documentation

# Run the Möbius recall/review cycle; this also checkpoints the next orientation.
python -m veracodex cycle "prior cycle state" --limit 5

# Inspect the spell registry, operation budgets, integrity status, and saved cycle state.
python -m veracodex spells
python -m veracodex mana
python -m veracodex audit
python -m veracodex status
```

To install the package and expose the `vera-codex` command, run `python -m pip install .` from the project directory. The module invocation `python -m veracodex` remains available and is convenient for local development.

The default database is `~/.vera_codex/codex.sqlite3`. Set `VERA_CODEX_HOME` or pass `--home /path/to/data` before a command to choose another location. For a portable test folder:

```bash
python -m veracodex --home ./local-test-data init
```

## Main commands

| Command | Purpose |
|---|---|
| `init` | Initialize the database and show state |
| `inscribe` | Create a typed, provenance-preserving memory |
| `ingest PATH` | Ingest an allow-listed text file or directory; skips secret-like/unsupported files and never executes content |
| `recall QUERY` | Search with transparent lexical ranking |
| `inspect ID` | Read one full record |
| `revise ID --reason ...` | Save a previous revision before changing a record |
| `link ID OTHER_ID --relation contradicts` | Add an explicit relationship or conflict |
| `conflicts` | Review declared contradictions without choosing a winner |
| `cycle QUERY` | Run the Möbius continuity/review cycle and persist its checkpoint |
| `audit` | Verify content hashes, SQLite integrity, links, review dates, and expiry |
| `export PATH` | Export records and links as JSON; restricted records are excluded by default |
| `backup PATH` | Create a full SQLite snapshot including the cycle and audit history |
| `erase ID --reason ... --confirm` | Permanently erase a record and its attached revisions/links |
| `spells`, `mana`, `status` | Inspect the capability registry, budget ledger, and current state |

`inscribe --content -` reads content from standard input, useful for longer notes:

```bash
cat research-note.txt | python -m veracodex inscribe --content - --kind source --source "research-note.txt" --verification source_supported
```

## Spell and mana model

The spell registry contains explicit, reviewed handlers such as `spell_inscribe_memory`, `spell_ingest_text_file`, `spell_recall_memory`, `spell_inspect_memory`, `spell_revise_memory`, `spell_erase_memory`, `spell_link_memories`, `spell_reconcile_contradictions`, `spell_run_mobius_cycle`, `spell_audit_memory`, `spell_export_memory`, and `spell_backup_memory`.

The default mana vector has four dimensions: estimated compute units, storage bytes, time milliseconds, and network bytes. These are **operation-level software budgets**, not fictional energy and not claims about actual CPU energy use. The default network allowance is zero because this engine performs local operations only. Battery telemetry is shown as unknown because this build does not include a platform battery adapter. The mana ledger records estimates, measured elapsed time, reported content/output bytes (not physical SQLite growth), record counts, allow/deny status, and error type.

## Möbius continuity cycle

Each cycle uses the previously saved orientation to order its primary recall pass. A second pass reads the candidate set in the opposite direction and flags records that deserve revalidation: unverified or inferred status, low confidence, due review, expiry, or explicit contradiction links. It then atomically saves the cycle number, next orientation, cursor, query hash, relevant IDs, and review IDs.

This is an engineering analogy to the Möbius strip's orientation reversal and continuous traversal, **not** a mathematical simulation of the surface. The cycle does not rewrite memory, infer truth, or change identity. It makes continuity measurable and inspectable.

## Search limits and honest boundaries

Retrieval is lexical BM25-style ranking with an exact-phrase bonus. It is explainable and offline, but it is **not semantic embedding search** and will not reliably find every paraphrase. Search returns the matched terms and score so users can inspect why a result appeared. The scan cap defaults to 10,000 records to avoid unbounded work; narrow by `--kind` or `--scope` when needed. A future embedding provider can be added behind an interface after tests establish that it improves recall without weakening provenance or privacy.

No spell executes user-supplied source code. No automatic web research, hardware control, model training, or self-modifying code is included. The spellbook operates only registered handlers.

## Test

```bash
python -m unittest discover -s tests -v
```

## Repository map

```text
Vera_Bishop_Codex_Mobius/
├── veracodex/       # Python package and CLI
├── tests/           # Standard-library unit tests
├── docs/            # Architecture, schema, operations, and design boundaries
├── examples/        # Small usage examples
├── pyproject.toml   # Zero-dependency package metadata
└── README.md
```

## License and originality note

The newly written implementation and project documentation are provided under the included MIT license. The license applies to this new project content; it does not grant rights to third-party code that may later be imported. Track and review licenses for any future dependencies. This is an educational and research scaffold, not a guarantee of production readiness or legal novelty.
