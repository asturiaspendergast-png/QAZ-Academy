# Memory schema and lifecycle

## Record fields

| Field | Meaning |
|---|---|
| `memory_id` | Stable UUID-like key |
| `kind` | Working, episodic, semantic, procedural, spatial, project, preference, source, or conflict |
| `content` | Verbatim record body |
| `content_hash` | SHA-256 integrity marker for the stored body |
| `source` | Origin label, such as user note, file name, URL title, or import source |
| `evidence_refs` | Optional identifiers or citations supporting the record |
| `verification` | Direct observation, user stated, source supported, inferred, hypothesis, unverified, or conflicted |
| `confidence` | A 0–1 confidence annotation, not a proof of truth |
| `scope` | Project/workspace boundary, e.g. `vera-bishop` or `stitchreaper-os` |
| `sensitivity` | Public, local, private, or restricted |
| `created_at`, `relevant_at`, `updated_at` | Separate recording and relevance times |
| `tags` | Searchable labels, not location containers |
| `expires_at`, `review_at` | Optional lifecycle checks |
| `metadata` | Small JSON object for domain-specific details |
| `revision` | Number of successful versions |

## Memory categories

- **Working:** short-lived active context or current task state.
- **Episodic:** an event with time/context and an origin.
- **Semantic:** a concept, definition, or claim with verification state.
- **Procedural:** a repeatable procedure or tested skill.
- **Spatial:** a place, entity-location association, or spatial relation.
- **Project:** project requirements, decisions, constraints, and milestones.
- **Preference:** an explicitly user-authorized preference, not an inferred identity attribute.
- **Source:** citation, document record, or source note.
- **Conflict:** a record reserved for conflict analysis; normal conflicts can also be represented as links between records.

These categories describe record purpose. They are deliberately not arranged into wings, rooms, drawers, or other architectural locations.

## Relationship types

`related_to`, `supports`, `contradicts`, `derived_from`, and `supersedes` are explicit graph edges. `contradicts` is stored in both directions so either record can be inspected from the conflict index. A relationship reason is optional but recommended.

## Revision and deletion

A revision stores a snapshot of the previous record plus a human-readable reason. The active row is then updated and its revision number increments. Erasure is different: it permanently removes the row, associated relationship edges, and that row's revision snapshots. A deletion audit event keeps the record identifier and stated reason but not the deleted content.

## Review and expiry

Review and expiry dates do not silently delete or rewrite records. The audit function reports due/expired IDs; the Möbius review pass can surface them alongside the underlying source and verification state. Retention policies can be tightened in later revisions without changing the record contract.
