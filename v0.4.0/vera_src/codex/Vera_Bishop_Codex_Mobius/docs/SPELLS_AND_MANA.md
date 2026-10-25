# Spellbook and mana contract

## A spell is a declared operation

Every spell specifies a name, version, description, permission label, required payload keys, preconditions, mana estimator, and handler. The runtime refuses unknown names, missing inputs, absent permissions, or estimates outside the configured ceiling. The registry is closed: user-provided text cannot register a new callable at runtime.

## Initial spell list

| Spell function | Operation | Permission |
|---|---|---|
| `spell_inscribe_memory` | Create a record | `memory.write` |
| `spell_ingest_text_file` | Ingest one allow-listed text file, idempotently | `memory.ingest` |
| `spell_recall_memory` | Search records | `memory.read` |
| `spell_inspect_memory` | Read one record | `memory.read` |
| `spell_revise_memory` | Revise and preserve old snapshot | `memory.revise` |
| `spell_erase_memory` | Permanently erase one record | `memory.erase` |
| `spell_link_memories` | Link two records | `memory.link` |
| `spell_reconcile_contradictions` | Report explicit conflicts | `memory.read` |
| `spell_run_mobius_cycle` | Recall + reverse review + checkpoint | `memory.read` |
| `spell_audit_memory` | Verify store integrity and lifecycle | `memory.audit` |
| `spell_export_memory` | Export records and links | `memory.export` |
| `spell_backup_memory` | Snapshot the full SQLite database | `memory.export` |

The command names are CLI-friendly; the function names form the stable operation vocabulary. The registry version and schema version should be incremented deliberately when their contracts change.

## Mana dimensions

- **Compute units:** a cheap estimate based on operation type, input size, and corpus size. It is not CPU cycles or a benchmark.
- **Storage bytes:** estimated bytes accepted for a new record, revision, or export. SQLite overhead makes a precise on-disk growth forecast impossible, so the estimate is labeled as a guardrail. The ledger separately records reported content/output bytes; that figure is not the physical growth of the SQLite file.
- **Time milliseconds:** an estimated budget before execution; observed elapsed milliseconds are stored separately.
- **Network bytes:** zero for the bundled local-only operations. A future network spell should need a new permission, a non-zero explicit budget, timeouts, and its own tests.

Battery, temperature, and platform resource readings are not available in the standard-library build. They must be reported as unknown until an adapter measures them. They must never be substituted with invented values.

## Wards

Permission wards are checked before a handler runs. The CLI requires `--confirm` for irreversible erasure and `--include-restricted` to include restricted records in JSON export. Mana wards prevent work whose estimated cost exceeds a configured operation ceiling. Wards are ordinary software checks and should be covered by tests.
