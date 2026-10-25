# Operations, recovery, and privacy

## Local storage

The default home is `~/.vera_codex`; `VERA_CODEX_HOME` or `--home` can override it. The SQLite database runs in WAL mode, enforces foreign keys, and uses atomic transactions for multi-table mutations. Directory/database permission changes are attempted where supported by the operating system; they are not a substitute for full-disk encryption or device account security.

## Backup

Use `backup PATH` to create a consistent SQLite snapshot. It includes records, revisions, audit entries, the mana ledger, and Möbius cycle history. Keep backups private: the cycle table stores the query text for reviewability and the database may contain personal records.

## Export

Use `export PATH` for a portable JSON file with records and links. Restricted records are excluded by default. Use `--include-restricted` only when the export destination is appropriate for the data. The export is written to a temporary sibling file and renamed atomically.

## Erasure

`erase MEMORY_ID --reason "..." --confirm` permanently removes the active record, its linked edges, and its revision snapshots. The audit event keeps the ID and stated reason, but not the content. This is intended to reduce residual text, not to certify forensic deletion from storage media or older backups.

## Recovery after interruption

A write transaction that fails before commit is rolled back. A completed Möbius cycle and its updated continuity state are committed together. If a process exits before that commit, the prior checkpoint remains authoritative and the incomplete cycle is not counted.

## Limits

The lexical scan limit defaults to 10,000 records. Individual memory bodies are capped at 1,000,000 UTF-8 bytes and metadata at 64 KiB. Query length is capped at 64 unique tokens. Use kind and scope filters to narrow searches instead of silently dropping records.

## Safe evolution

New retrieval engines, file-ingestion adapters, or external providers should be added behind tested interfaces. New network capabilities require explicit permission, network mana, timeouts, provenance, and opt-in configuration. New spells must not gain arbitrary file, credential, shell, or hardware access by default.
