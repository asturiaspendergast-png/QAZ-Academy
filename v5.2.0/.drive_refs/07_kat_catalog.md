# Kat — Monolithic Hierarchy Catalog (living document)

**Started:** 2026-09-25. **Status:** first pass — structure and triage, not a finished index. Nothing has been moved, renamed, merged or deleted anywhere; this is discovery and mapping only.

## Protocol for every session that touches this file

1. Read this whole file before doing anything else in `Kat/`.
2. Whatever you find — a file, a folder, a whole project — gets a place in the hierarchy below, even if it seems unrelated to everything else. "Doesn't fit anywhere yet" goes in **§6 Unsorted / personal**, not left out of the catalog.
3. If a folder belongs to a known project (Vera, QAZ, GROK...) but the specific item inside it doesn't — e.g. a non-Vera file sitting in a Vera folder — note it under that project's **misplaced items** list, not silently under the project's main tree.
4. Append, don't rewrite. Add a dated entry; if something here turns out wrong, correct it in place and say so, but don't delete the record that it was once believed otherwise.
5. Mark every item you personally opened as **seen** in §7. Untouched items stay marked **unseen** — don't imply coverage that didn't happen.
6. This file is one connected Google account's view (see `ACCOUNTS_AMENDMENTS_LOG.md`). Content from other accounts only appears here if already shared in; say so wherever that's the case.

---

## 1. The account-level picture

One connected Drive (asturiaspendergast@gmail.com) with real structure, plus at least one other (alchamystic@gmail.com) whose content surfaces here only where shared. See `ACCOUNTS_AMENDMENTS_LOG.md` for the full account list and the ownership caveat (Mary Gilbert unconfirmed).

## 2. Top-level map — what's actually at Drive root right now

Root holds **two kinds of things**: project folders that belong in the hierarchy below, and a long tail of personal / unrelated items that don't (§6). Project-relevant top-level items:

| Item | Kind | Created | First read | Belongs to |
|---|---|---|---|---|
| VBProject | folder | 2026-07-19 | multiple passes | Vera §3 |
| VBStruct | folder | 2026-09-19 | built by me, this account | Vera §3 (canonical structure) |
| **scaffolding VB** | folder | 2026-09-22 | this pass, shallow | Vera §3 — **competing structure, see 3.4** |
| 00_ARCHIVE_SYSTEM | folder | 2026-09-22 | not yet opened | Vera? — unconfirmed |
| Project_Vera | folder | 2023-10-13 | not yet opened | Vera — oldest surviving folder, predates everything else |
| Project Bishop | folder | 2026-09-08 | not yet opened | Vera — per earlier session, may actually be a *different* project ("mempalace") wrongly named after Bishop |
| Redundant | folder | 2026-09-25 | opened — **empty** | unassigned; name implies a dedupe/quarantine target someone set up but never used |
| QAZ Academy | folder | 2026-09-20 | built by me, this account | QAZ §4 (canonical — the education site) |
| **QAZ folder** | folder | 2026-09-24 | this pass | **not the education site — see 4.3** |
| Grok workspaces sets reference | folder | 2026-09-24 | not yet opened | GROK §5 |
| Programming education stuff for html project | folder | 2026-09-24 | not yet opened | likely QAZ §4 (programming-courses ask) — needs confirming, may duplicate work already done |
| Possible books a thesis materials | folder | 2026-09-24 | not yet opened | unclear — research material, project unconfirmed |
| ai / USERS / my python codes / my_web_project | folders | 2023-10-13 | not yet opened | unclear — oldest folders on the drive, predate all named projects |
| ~14 loose Vera files at root (vera_profile.ts, VERA_DETAILS_ENRICHMENT.md, site.json, og.jpg, x-banner.jpg, QAZ_Studio_Archives.html, store_vfs_overlay.ts, StitchReaperOS_vera_dialog.tsx, RULE_ENGINE_INTEGRATION_INVESTIGATION.md, VERA_CORE_MIGRATION_SESSION.md, VERA_AND_OG_INTEGRATION_LOG_PLAN.md, FUTURE_UPDATES_AND_UPGRADES_LOG.md) | loose files | 2026-09-21 | 2 of 14 read | Vera §3 — **should move inside VBStruct, not stay loose at root** |
| AI_MULTI_DRIVE_MASTER_PLAN_ROADMAP_CHARTER v1.0 & v2.0 (.md + .pdf) | loose files | 2026-09-22 | not yet read | **directly relevant to this exact task** — a prior session apparently already tried to plan the multi-drive/multi-account merge. Read before going further; may supersede parts of this file. |

---

## 3. Vera / VBProject hierarchy

**Canonical structure (built 2026-09-19, this account):**
```
VBStruct/
├── Developer/ (host tooling, quarantine/)
├── Python/ (vera_core — now has a real README describing runtime/, cognition/, memory/, learning/, personality/, production_rules/, thought_lattice/, bridge/, adapters/, cli/, data/ — populated by a later session, confirmed working per vera_core_README.md)
├── Shell/ (GROK log research docs)
├── Sandbox/
├── _INBOX_UNSORTED/
└── archives/
```
Full detail, undo log and open questions: `VBStruct/VBSTRUCT_README_AND_ACTION_LOG.md` and `Shell/GROK log/GROK_log_ROADMAP_2026-09-18_rev2.md`.

### 3.1 What's new since that structure was built
`Python/vera_core` is no longer empty — a later session filled it in (per `vera_core_README.md`, read this pass). Worth a fresh read of that whole tree before assuming rev2's "v4.7 not found" gap is still open.

### 3.2 Loose Vera material at Drive root (misplaced)
The ~14 files listed in §2 belong inside `VBStruct/`, not at root. Two read this pass:
- `site.json` — OG/share metadata for "StitchReaper Terminal", confirms the fictional StitchReaperOS/QAZ-Studio-Archives game branding also has root-level assets (`og.jpg`, `x-banner.jpg`).
- `VERA_DETAILS_ENRICHMENT.md` — a 2026-09-20 pass that added character/dialog detail (Aoife pronunciation, OCEAN affect, Lerk companion, the private "Tommy" nickname rule, Irish speech texture, house-laboratory backstory) into `profile.ts`/`PERSONALITY`/conversation rules. Lists what's still design-only: Plutchik micro-animations, full comparative re-read pipeline, Gaeilge code-switching, MemPalace L0–L3 UI, save-v2 persistence.

Not yet read: RULE_ENGINE_INTEGRATION_INVESTIGATION.md, VERA_CORE_MIGRATION_SESSION.md, VERA_AND_OG_INTEGRATION_LOG_PLAN.md, FUTURE_UPDATES_AND_UPGRADES_LOG.md, vera_profile.ts, StitchReaperOS_vera_dialog.tsx, store_vfs_overlay.ts, QAZ_Studio_Archives.html.

**Proposed placement (not yet done):** move all ~14 into `VBStruct/Shell/` (the game-facing TS/dialog files) or `VBStruct/Python/vera_core/` (the profile/rule-engine docs) once each is actually identified — same "identify before renaming" discipline as the original VBtree pass.

### 3.3 Vera OP — a different thing, don't merge on name alone
Two separate sightings of a project sharing the "Vera" name but not the Vera Bishop / StitchReaperOS game:
- `07_VeraOP_NCA_LegitimateBuild_2026` (inside VBProject's numbered folders, per the original discovery log) — "same name, unrelated codebase," never opened.
- `Vera_OP_AI_Girlfriend` — found this pass via a search result, owned by **alchamystic@gmail.com**, not linked from anywhere in the asturiaspendergast root tree I can see. Different framing entirely (a companion-app concept, not the game character). Not opened. Flagging rather than assuming it belongs in this hierarchy at all — worth the user confirming whether this is the same effort under a different account, a scrapped alternate direction, or genuinely a separate project before it gets filed anywhere.

### 3.4 Competing structure: "scaffolding VB"
A second, later attempt (2026-09-22) at the same job VBStruct already did, using a different scheme — numbered folders like `01_core_engine/` rather than the four-env model. Only opened one level deep this pass. This needs a decision, not a merge-by-default: pick one structure (most likely VBStruct, since it's already populated and referenced elsewhere) and either fold scaffolding VB's contents in or archive it as superseded.

### 3.5 00_ARCHIVE_SYSTEM
Not opened. Name suggests it may already be *someone's* attempt at the same archives/dedupe job §8 proposes — check before building a second one.

---

## 4. QAZ hierarchy

**Canonical (this account, built 2026-09-19–23):** `QAZ Academy/` — the Master Hierarchy explorer (21 domains, 224 subtopics, now with domain descriptions), `Mathematics/` (placement test + workbook generator, published), and the design/decision docs alongside them. Full detail in that folder's own files.

### 4.1 The much deeper design layer, in Notion
Read in an earlier pass this conversation, not re-summarized in full here: a Four-Catalog Architecture (Knowledge/Skills/Methods/Roadmaps), a Controlled Node Specification (QAZ-XXX numbered units, 14-section schema), an Assessment Catalog pilot, and an Implementation Roadmap that puts "large-scale curriculum population" *after* a validated pilot. The education-site build so far is a lighter-weight, practical layer on top of the hierarchy that roadmap calls the "navigation layer" — not an implementation of the full node/assessment/decision-engine system. That's a much bigger, separate undertaking than a website build; flagging the distinction rather than conflating the two.

### 4.2 A prior side-branch, noted for completeness and then set aside
A separate session (2026-09-20/21) folded the *same* hierarchy file into the fictional StitchReaperOS game as in-world lore ("QAZ Studio Archives," a character named QAZ with an invented backstory). That's the game-fiction thread (§3), unrelated to the real education site. Not touched further here.

### 4.3 "QAZ folder" is not QAZ Academy
Despite the name, this 2026-09-24 folder holds two unrelated things, duplicated on upload:
- `MASTER_PLAN_ROADMAP-QAZ_CHARTER.md` (113 KB, two copies) — likely a full export of the Notion design in §4.1; not yet read in this form, worth comparing against what was already read from Notion directly.
- `Junipers_Breeze_Complete_Story_Bible.md` (54 KB, two copies) + `story_master_checklist_updated.md` — a creative-writing project ("Juniper's Breeze") that has nothing to do with QAZ. Misfiled by name only.

**Proposed placement (not yet done):** the charter doc into `QAZ Academy/` (dedupe the two copies first); Juniper's Breeze into a creative-writing home — `OtherCreativeWritingArchive` or `LumeSaga`, both already at root — once one of those is confirmed as the actual creative-writing catalog.

---

## 5. GROK hierarchy

`Shell/GROK log/` inside VBStruct is the canonical one (34 files, migrated 2026-09-19). `Grok workspaces sets reference` at root (2026-09-24) is a separate, unopened folder — likely holds the `grok-workspace*.zip` archives referenced throughout the GROK log docs, but not confirmed. Next dig target.

---

## 6. Unsorted / personal — deliberately not forced into the hierarchy above

Per the protocol in the header, these were seen at Drive root but don't belong to any project: `Realms Unveiled: The Chronicles of the Elemental Guardians`, `Dark Fantasy Twists`, `Baron Of Tempest Lore...`, `wizard of war` (two identical copies, different doc IDs — real duplicate), `A Strike On The Clock`, `weapon class`, `OtherCreativeWritingArchive`, `LumeSaga` (all creative writing — worth their own catalog pass some day, not this one); `Resume`, `T-mobile consumer grievance lawsuit proposal`, `PSH Match Notification_EACA MaLi_copy.pdf`, a Bible-verse-titled note, a short note on slur etymology (title not reproduced here), `keto burger`, `bluetooth_content_share`, `ascii-art (1)`, `Synaptic response prime` — personal/unrelated, left exactly as found. A handful of very old (2023) zips (`ricehybrid*.zip`, `VeraAI.zip`) and one large one (`fixing.zip`, 39 MB) are also untouched.

---

## 7. Index catalog — seen vs. unseen (this pass)

**Seen this pass:** accounts i own.jpg (image, read) · Redundant/ (empty) · scaffolding VB/01_core_engine (name only) · QAZ folder/ (listed) · Vera_OP_AI_Girlfriend (metadata only) · site.json · vera_core_README.md · VERA_DETAILS_ENRICHMENT.md.

**Named but unseen — next dig targets, roughly smallest/quickest first:** AI_MULTI_DRIVE_MASTER_PLAN_ROADMAP_CHARTER v1.0/v2.0 (md+pdf, likely the single most relevant unread thing here) · RULE_ENGINE_INTEGRATION_INVESTIGATION.md · VERA_CORE_MIGRATION_SESSION.md · VERA_AND_OG_INTEGRATION_LOG_PLAN.md · FUTURE_UPDATES_AND_UPGRADES_LOG.md · vera_profile.ts · StitchReaperOS_vera_dialog.tsx · store_vfs_overlay.ts · QAZ_Studio_Archives.html · 00_ARCHIVE_SYSTEM/ · Project_Vera/ · Project Bishop/ · Grok workspaces sets reference/ · Programming education stuff for html project/ · Possible books a thesis materials/ · ai/, USERS/, my python codes/, my_web_project/ (the four 2023 folders) · everything inside VBProject's own numbered folders 02–19 · everything inside scaffolding VB below 01_core_engine.

---

## 8. What this pass did *not* do

Did not open any zip/archive. Did not read the two large charter docs. Did not go past one level into any newly-found folder. Did not touch alchamystic@gmail.com content beyond metadata already visible from a search. Did not move, rename or merge anything — every "proposed placement" above is exactly that, a proposal. Did not resolve the VBStruct-vs-scaffolding-VB or QAZ-Academy-vs-QAZ-folder duplication; both need a human call on which is canonical, same as the VBtree variant groups did.

## 9. Suggested next dig (in order)
1. `AI_MULTI_DRIVE_MASTER_PLAN_ROADMAP_CHARTER_v2.0.md` — almost certainly overlaps this exact task; read it before this catalog goes further, so effort isn't duplicated a third time.
2. The remaining ~12 unread loose Vera files at root, then move the identified ones into VBStruct.
3. One level into `00_ARCHIVE_SYSTEM`, `Project_Vera`, and `Project Bishop` — each could turn out to already be doing part of this job.
4. Decide scaffolding-VB-vs-VBStruct and QAZ-folder-vs-QAZ-Academy.
5. `Grok workspaces sets reference/` and `Programming education stuff for html project/` — the second may already overlap the QAZ Academy programming-courses task.
