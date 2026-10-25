# Architecture and subsystem boundaries

## Data flow

```text
CLI / Local caller
       │
       ▼
Spellbook ── permission ward ── mana ward
       │
       ▼
Declared spell handler
       │
       ├── MemoryService ── SQLite record store
       │       ├── provenance and revision history
       │       ├── relation graph and contradiction index
       │       ├── content hash audit
       │       └── export / backup
       │
       └── Möbius engine
               ├── primary recall traversal
               ├── reverse revalidation traversal
               ├── cycle checkpoint
               └── persistent phase flip
```

## Responsibilities

### Domain
`domain.py` defines allowed memory categories, verification states, sensitivity levels, relationship types, and read-only record representations. It contains no persistence or reasoning side effects.

### Database
`database.py` owns schema creation, transaction handling, foreign-key enforcement, and low-level auditing. Writes that affect multiple tables use `BEGIN IMMEDIATE` and either commit as a unit or roll back.

### Ingestion
`ingestion.py` discovers only allow-listed text files, skips hidden/build/secret-like paths by default, refuses symlinks, enforces size caps, and decodes UTF-8 without lossy replacement. Content is stored as data; scripts are never executed. Re-ingestion of an unchanged source is idempotent, and changed content creates a new memory linked to the prior source record.

### Memory service
`service.py` validates records and applies the data lifecycle. It preserves content exactly as supplied; content hashes are used to detect accidental changes, not to normalize the record. Edits create revision snapshots. Permanent erasure deletes the record, attached links, and attached revision snapshots while leaving a minimal audit event without a copy of the deleted text.

### Retrieval
`retrieval.py` uses a transparent BM25-style lexical ranker. Match explanations show terms and exact-phrase status. Confidence and verification labels remain visible metadata rather than hidden truth multipliers.

### Spellbook and wards
`spellbook.py` is a closed registry of named operations. A spell declares its permission, required fields, preconditions, version, and mana estimator. The invoking caller supplies its permission grants; the CLI only grants erase permission after explicit `--confirm`.

### Mana
`mana.py` presents per-operation ceilings for estimated compute units, storage bytes, time, and network bytes. The estimate is a guardrail rather than a hardware profiler. Actual wall time is measured with a monotonic timer. No hardware battery reading is invented.

### Möbius continuity
`mobius.py` loads the prior persisted orientation, performs a recall pass, performs a reverse-orientation revalidation pass, and writes a single atomic checkpoint. Its corpus remains intact across cycles. Results are references to original records; the cycle will not silently rewrite their content.

## Design invariants

1. Record content and provenance must be inspectable.
2. A conversation statement or inference is not automatically a verified fact.
3. Conflicts must remain visible until a human or an explicitly governed process resolves them.
4. Generated or stored content is never executed as Python by this project.
5. Every spell must be registered before it can be invoked.
6. A denied permission or exceeded mana ceiling prevents the handler from running.
7. An interrupted multi-table write is rolled back.
8. A completed Möbius cycle is recorded before its next orientation becomes visible.
9. The cycle never increases a record's confidence or verification state.
10. Export and deletion are explicit operations; restricted memory is excluded from ordinary JSON exports.
