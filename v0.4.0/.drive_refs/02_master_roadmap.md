# MASTER ROADMAP &amp; INDEX — Everything, As of 2026-10-13

**What this is:** the single top-level map of every project, file location, duplicate, and open decision across this whole effort — Vera Bishop/VBStruct, QAZ Academy (hierarchy, math, programming course), and Kat's own meta-catalog of itself. Built in direct response to a request to get fully briefed on "everything, where it's found," before acting on the new StitchReaperOS vision in `STITCHREAPEROS_MASTER_VISION_THOMAS_BRIEF.md` (same folder — **read that one first**, this one is the inventory underneath it).

**How this document works:** it summarizes and points rather than re-copying. Every existing detailed doc stays the source of truth for its own area; this is navigation across all of them. Living document — append corrections, don't delete history.

---

## 1. Top-level project index

| Project | Drive home | Status | Full detail |
|---|---|---|---|
| **Kat** (this meta-catalog) | Drive root → `Kat/` | Active, this is it | §2 below |
| **Vera Bishop / VBProject / StitchReaperOS** | Drive root → `VBProject/`, `VBStruct/` | Structured, several open decisions | §3 |
| **QAZ Academy — Master Hierarchy** | `QAZ Academy/` | 21 domains/224 subtopics, descriptions done, one-layer-deeper not done | §4.1 |
| **QAZ Academy — Mathematics** | `QAZ Academy/Mathematics/` | Placement test + workbook generator, live, Phase A complete | §4.2 |
| **QAZ Academy — Programming (QAZ 3.0 course)** | `QAZ Academy/Programming/` | 23 units built, 8 fully expanded (00–07), rest at original depth | §4.3 |
| **Books and Novels** | `BOOKS_AND_NOVELS/` | One project filed (Juniper's Breeze), 12 more known, unfiled | §5 |
| **StitchReaperOS Master Vision** | `Kat/STITCHREAPEROS_MASTER_VISION_THOMAS_BRIEF.md` | New, 2026-10-13, governs direction forward | separate doc |

---

## 2. Kat itself — the meta-catalog's own files

All at Drive root → `Kat/` unless noted.

- `ACCOUNTS_AMENDMENTS_LOG.md` — the 10-account ownership record; Mary Gilbert still unconfirmed; home-base-sharing still not done.
- `KAT_MASTER_HIERARCHY_CATALOG.md` — first-pass combined map (2026-09-25), largely superseded in detail by later addenda below but still the right starting read for structure.
- `KAT_ADDENDUM_CHARTER_FOUND.md` — reconciles the `AI_MULTI_DRIVE_MASTER_PLAN_ROADMAP_CHARTER` governance doc against Kat's own conventions.
- `KAT_ADDENDUM_2_QAZ_VERA_CHARTER_READ.md` — full read of `QAZ_CHARTER_MASTER_ARCHIVE_VERA_UPDATE_UPGRADE.md`; this is where the QAZ 3.0 curriculum charter and its Vera-source-allocation half were pulled apart into two tracks.
- `SESSION_IDENTITY_LOG.md` — session naming convention ("Sprawling Silverbawls" / SSLG), for telling sessions/accounts apart.
- `SESSION_CONTINUATION/` — the formal 8-file continuation package (`PROGRESS_LOG.md`, `COMPLETED_ITEMS.md`, `PENDING_ITEMS.md`, `DECISIONS.md`, `UNRESOLVED_ITEMS.md`, `PERMISSIONS.md`, `TRUSTED_SOURCES.md`, `NEXT_ACTIONS.md`), plus five dated `PROGRESS_LOG_ADDENDUM_*.md` entries chronicling everything since. **This folder is the most up-to-date single source for "what's pending" — read `NEXT_ACTIONS.md` and the newest addendum first.**
- `STITCHREAPEROS_MASTER_VISION_THOMAS_BRIEF.md` — new, this session.
- This file.

---

## 3. Vera Bishop / VBProject / StitchReaperOS

**Canonical structure:** `VBStruct/` (Developer, Python/vera_core, Shell, Sandbox, _INBOX_UNSORTED, archives) — built 2026-09-19, since populated further by other sessions (`vera_core` now has a real README describing a working layout).

### 3.1 Open structural decision, still unresolved
A competing structure, **`scaffolding VB/`**, exists at Drive root using a different (numbered-folder) scheme, built after VBStruct. Nothing has been merged or retired. **This should be the first thing resolved once OS-level work actually starts**, since the new vision brief explicitly plans to build on "the hierarchical scaffolding already made" — worth confirming with Thomas whether that means VBStruct, scaffolding VB, or a fresh merge of both before committing engineering time on top of either.

### 3.2 Known content gaps
- `vera_live_v4.7.zip` (the mature Markov + production-rule + ThoughtLattice engine referenced in changelogs) has never been located in Drive — may only ever have existed as a chat attachment.
- VBtree's 75 source files are identified and manifested (`VBStruct/Python/VBtree_MANIFEST_2026-09-18.md`) but not renamed or sorted into the real tree yet.
- The Bridge Trace Contract (v0) is specified conceptually (`GROK_log_ROADMAP_2026-09-18_rev2.md`) but has no actual implementation on either the Shell or Python side.
- Three large archives (V2.zip 741MB, StitchReaperOs.iso 1.6GB, rebuilt.exp.rar 496MB) are still untouched at VBProject root.

### 3.3 Upgrade/polish ideas for this track
- Resolve VBStruct-vs-scaffolding-VB before any OS-level engineering begins (see §3.1) — doing this first avoids building twice.
- Locate or reconstruct the v4.7 engine; without it, "the mature Vera" referenced throughout older docs doesn't actually exist anywhere accessible.
- Implement Bridge Trace Contract v0 for one real verb end-to-end (the original rev2 roadmap's own next step) as the proof-of-concept the new vision's "bridge-first, then evolve" build discipline (vision brief §3) calls for.

---

## 4. QAZ Academy

### 4.1 Master Hierarchy (the original explorer)
21 domains, 224 subtopics, domain-level descriptions merged in. **Not done:** pushing subtopics one layer deeper (short descriptions per subtopic) — this was the original ask from the very first QAZ Academy session and is still outstanding, independent of everything that's happened since with the programming course specifically.

### 4.2 Mathematics
`QAZ Academy/Mathematics/` — placement test (30 items, 15 core bands) + auto-generated printable workbook generator (57 problem generators across 17 bands, 1–100 pages). Built, tested (Node + Playwright), published as a live artifact. Per the new vision brief, this is itself scaffolding for an eventual OS-level implementation, same as everything else HTML — the content/pedagogy design carries forward regardless of final delivery medium.

**Flagged, not resolved:** overlap between this tool's math content and QAZ 3.0's own "Science Masterplan" (Units 23–24) — two different math tracks exist, never reconciled.

### 4.3 Programming (the QAZ 3.0 course) — unit-by-unit status

Canonical source: `QAZ_3.0_MASTER_PLAN.md` and `QAZ_3.0_MASTER_ROADMAP.md`, both in `QAZ Academy/Programming/`. Live build: the published course artifact, Drive-synced periodically to the same folder (latest checkpoint: `QAZ_course_checkpoint_unit00-05full_06-22outline.html`, 114KB — **note: this checkpoint predates Units 06–07's full expansion**, a newer sync is due).

| Unit | Topic | Depth | Polish/upgrade ideas |
|---|---|---|---|
| Intro | Hacked-terminal sequence | Built, skippable, tested | Could use a second variant line set so repeat visits don't feel identical |
| 00 | Barebones Linux Build | **Full 13-part lesson** | None pending — this is the template standard |
| 01 | Shell Foundations & Hardening | **Full 13-part lesson** | None pending |
| 02 | Recon/Scanning/Enumeration | **Full 13-part lesson** | None pending |
| 03 | Python Systems | **Full 13-part lesson** | None pending |
| 04 | C/C++/Memory | **Full 13-part lesson**, example actually compiled | None pending |
| 05 | Cross-Platform Scripting | **Full 13-part lesson** | PowerShell half unexecuted (no PowerShell host in this sandbox) — worth a real Windows-side verification pass eventually |
| 06 | Networking/Packet Analysis | **Full 13-part lesson** | Working example is accurate syntax, **not executed** (no network access/tcpdump in this sandbox) — real verification would strengthen it |
| 07 | Web/API Security | **Full 13-part lesson**, vulnerability actually exploited and fixed live | None pending |
| 08–22 | Reverse engineering through Compilers/DSLs | **Condensed depth only** (5 sub-points + one assignment + mentor note, no working example/terminology sheet/guided lab/troubleshooting/acceptance test yet) | Each needs the same full-lesson treatment as 00–07, one at a time, per the explicit instruction to go in order |
| 23–24 | Math/Physics/Chem/Bio (Phase E) | **Not started** | Blocked on the Mathematics-overlap question above |
| 25 | Legacy Capstone (Phase F) | **Not started** | Depends on everything above existing first |

**General polish ideas across all units:** a persistent per-viewer "progress" indicator in the nav (which units visited) would help as the unit count grows; the nav bar itself will need a different pattern than a flat scrolling row once all 26 units exist (dropdown or grouped-by-phase, not 26 flat buttons).

---

## 5. Books and Novels

`BOOKS_AND_NOVELS/Junipers_Breeze/` — fully filed and logged (`00_BOOK_MASTER_LOG.md`, `01_BOOK_LOG_ADDENDUM.md`), duplicate Story Bible copies confirmed identical. A portfolio-wide checklist (`story_master_checklist_updated.md` at `BOOKS_AND_NOVELS/` root) names **12 more titles** (high-fantasy projects: *The Knight of the Twilight King*, *Chrono Sorcerer*, *Eldritch Bane*, and others) that correspond to loose, unopened files still sitting at Drive root. **Not started.** One naming discrepancy flagged, not resolved: the checklist says "Bain Of Tempest Lore," the root file is named "Baron Of Tempest Lore."

---

## 6. Duplicate registry — every known duplicate/competing pair, in one place

| Pair | Relationship (best current read) | Recommendation |
|---|---|---|
| VBStruct vs. "scaffolding VB" | **Different schemes, not hash-compared.** VBStruct uses the 4-env model and is populated/referenced elsewhere; scaffolding VB uses numbered folders, built later, shallow so far. Not confirmed whether any files are literally duplicated between them or just the *organizing scheme* competes. | Needs a human call before OS-level work starts (§3.1). Not a bridge-adapter case — this is a structure decision, not two working components that need to interoperate. |
| QAZ Academy vs. former "QAZ folder" | **Resolved.** QAZ folder was never a competing hierarchy — it held the QAZ 3.0 charter (now properly homed in `Programming/00_SOURCE_CHARTER/`) and an unrelated story, now in `BOOKS_AND_NOVELS/`. Folder is empty, can be deleted. | No action needed beyond optionally deleting the now-empty folder. |
| `MASTER_PLAN_ROADMAP-QAZ_CHARTER` vs. `QAZ_CHARTER_MASTER_ARCHIVE_VERA_UPDATE_UPGRADE` | **Confirmed same lineage, not duplicate content** — the second fully retains the first verbatim plus new Vera-allocation material prepended. One canonical copy of each kept in `00_SOURCE_CHARTER/`; redundant upload-retry copies (many, confirmed by matching size + near-simultaneous timestamp) moved to `duplicates_superseded/`. | Done, no further action. |
| Story Bible ×4 copies (Juniper's Breeze) | **Confirmed identical** — two read in full, matching content; all four share identical byte size and near-simultaneous upload time. | Done — kept all four, one marked canonical, per no-delete policy. |
| "Vera" (game companion) vs. "Vera OP" (`07_VeraOP_NCA_LegitimateBuild_2026`) vs. "Vera_OP_AI_Girlfriend" (alchamystic@gmail.com) | **Name collision only, not the same project** — explicitly logged early on as "same name, unrelated codebase" for the first pair; the third was only ever seen at the metadata level, never opened. | Don't merge on name alone. If OS-level Vera work touches this, confirm with Thomas which (if any) of these feed into the real Vera Bishop before assuming. |
| QAZ 3.0 curriculum vs. QAZ Academy's general 21-domain hierarchy vs. "Project QAZ" (Notion's 4-Catalog Architecture) | **Three different scopes under one brand name**, per earlier analysis: QAZ 3.0 is StitchReaperOS-universe curriculum (confirmed, per this session's new brief, now the *intended* real integration — see vision brief §4); the 21-domain hierarchy is the general-education site; Notion's 4-Catalog work is a deeper, mostly-unimplemented learning-science architecture. | Not a bridge-adapter case in the technical sense — more a documentation-scope question, now substantially clarified by the new vision brief. Worth a short note added to the Master Hierarchy site itself eventually, so a future reader isn't confused the way earlier sessions were. |

**On "bridge adapters" for the above:** per Thomas's build discipline (vision brief §3), a bridge adapter is the right tool specifically when two *working, functionally-distinct components* need to interoperate without being merged yet — not a general fix for "two things exist with similar names." Of everything above, only the Vera/QAZ "twins" relationship (§7 of the vision brief) is actually that kind of case, and it's explicitly unresolved pending Thomas's input.

---

## 7. Bridge adapter architecture — consolidated reference

Pulled together from three places this now spans:

1. **Original spec** (`MULTI_ENV_SANDBOX_BRIDGE_ARCHITECTURE.md`, read in the very first VBStruct session): verb + object id + props patch, travelling Shell → Python; Python replies with object state + reasoning trace. Each environment (Developer/Python/Shell/Sandbox) touches only its own folder and talks through the bridge, never shared raw handles.
2. **Trace Contract v0 proposal** (`GROK_log_ROADMAP_2026-09-18_rev2.md`): maps the in-game nine-field CognitiveTrace to candidate Python-side sources, with the invariant that Python *proposes*, Shell/Sandbox *apply* — learning only happens as a side effect of an authorized, successful action.
3. **StitchReaperguildOS's own bridge rule** (read via the QAZ charter's Appendix A): interface → adapter → capability check → permission check → operation → result → audit/event, for every cross-environment call. Versioned interfaces (`vera.api.v1`, `terminal.api.v1`, etc.).
4. **Thomas's build discipline** (new, vision brief §3): bridges are explicitly temporary scaffolding — build one, log tests against it, then rewrite it into a more direct "connecting algorithm" once the component behind it is trusted. Not a permanent abstraction layer by default.

**Net read:** all three technical descriptions agree with each other already (this is good — three independent passes converged on compatible designs). What's new from Thomas is the *lifecycle* — bridges aren't meant to live forever, they're a validation step. Nothing has been built against any of this yet; Unit 17 and 19's STRIDE/trust-boundary teaching content in the QAZ course is conceptually aligned with it but not wired to any real implementation.

---

## 8. Consolidated next actions, priority order

1. **Read `STITCHREAPEROS_MASTER_VISION_THOMAS_BRIEF.md` fully** if not already done — it governs everything below.
2. Get Thomas's direct clarification on the Vera/QAZ "twins" code-sharing question (vision brief §7) — this blocks any real architectural decision about shared vs. separate codebases.
3. Resolve VBStruct vs. scaffolding VB (§3.1/§6) before starting OS-level engineering on either.
4. Continue the QAZ 3.0 course's unit-by-unit full-lesson expansion, 08 onward, in order (§4.3) — independent of the OS-level pivot, this work isn't wasted either way per vision brief's own framing.
5. Investigate WSL2 and Wine as compatibility-layer precedent (vision brief §2) — research task, no implementation yet.
6. Decide the Mathematics-vs-Science-Masterplan overlap (§4.2) before Phase E work starts.
7. File the 12 remaining novel-portfolio titles into `BOOKS_AND_NOVELS/` (§5) — lower priority, unrelated to the OS pivot, whenever there's a lighter session.
8. Share `Kat/` out to the other confirmed-owned accounts once home base is formally confirmed (`ACCOUNTS_AMENDMENTS_LOG.md`, still open).

---

## 9. What this document did not do

Did not re-verify every file's current byte-for-byte state (relied on this session's own accumulated record, which is extensive but not re-checked line by line against Drive this pass). Did not open or catalog the 12 unfiled novel projects beyond naming them. Did not attempt to resolve the Vera/QAZ twins question, the VBStruct/scaffolding-VB decision, or the Mathematics/Science-Masterplan overlap — all three are flagged, deliberately, not guessed at.
