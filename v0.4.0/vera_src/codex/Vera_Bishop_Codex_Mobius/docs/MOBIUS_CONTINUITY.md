# Möbius continuity and revalidation

## Intent

Vera's memory must not appear to reset when a loop ends or the process restarts. The Möbius engine records a small durable state machine alongside the memories themselves.

## Persisted state

- completed cycle number;
- orientation used at the start of the most recent cycle and the orientation expected next;
- last inspected record cursor;
- hash of the last query;
- IDs returned by the last recall pass;
- IDs surfaced for review;
- immutable row for every completed cycle, including metrics and results.

## One cycle

1. **Read prior state.** Load the current cycle number and orientation from SQLite.
2. **Recall pass.** Traverse the ordered record set in the current orientation and rank records by lexical evidence.
3. **Reverse pass.** Traverse the record order in the opposite direction and flag relevant records that have uncertainty, low confidence, due review/expiry, or explicit contradiction edges.
4. **Preserve uncertainty.** The reverse pass labels review reasons; it does not rewrite a memory, choose a winning source, or increase confidence.
5. **Commit.** Save the results, review IDs, cursor, timing, and incremented cycle number. Flip the next orientation.
6. **Continue.** The next cycle starts from the saved orientation and checkpoint. The record corpus stays in place.

The starting orientation controls deterministic tie-breaking and review traversal. It does not imply that reversing iteration provides human-like reflection. The benefit is operational and testable: a repeated query can be audited across cycles, and the engine's prior state survives exit/restart.

## Why two passes?

A recall-oriented view helps locate relevant records. A revalidation-oriented view asks whether those records have unresolved status, stale lifecycle dates, or an explicit contradiction neighbor. This aligns with Vera's source-of-truth, provenance, confidence, conflict-retention, and reversible-learning principles. The two views are complementary but neither is an oracle.

## What is not claimed

This is not a geometric model, neural architecture, memory theory, consciousness model, or proof of AGI. The Möbius strip provides a metaphor for continuous traversal with orientation change. Correctness comes from durable checkpoints, tests, preserved evidence, and observable behavior.
