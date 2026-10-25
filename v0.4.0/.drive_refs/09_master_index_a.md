# MASTER INDEX — Kat (root)
**Purpose:** one living map of everything across Tom's connected Google Drive accounts — what exists, where, what state it's in, and what each work session did. Extend this file; don't replace it. Follow the existing `GROK_log` session-log convention found inside the QAZ archive (below) for new dated entries.

**Accounts in play** (per Tom, not independently verifiable from here):
- `alchamystic@gmail.com` — older personal Drive. Root-level: 200+ creative-writing docs, AI SCHOOL, Analogy, stitch, Lawsuit proposal, roms/Roms/USA, an old Android phone-backup tree (confirmed empty by sampling), SMS/call-log exports, a Facebook data export, a 2020 tax return. Tom is handling the phone-backup/SMS/Facebook cleanup manually.
- `asturiaspendergast@gmail.com` — active working account. Root-level: VBProject, QAZ folders, Mitosis Amusamentum artbook set, scaffolding VB, Kat (this folder), plus a large `1plMgN1CD…`/`1pm-JmJLaG7…` folder pair holding ~60 zips of well-known public GitHub repos (scikit-learn, opencv, keras, pandas, etc.) from Oct 2023 — reference downloads, not Tom's own code; logged here but not worth unpacking further.

---

## 0. StitchReaperguildOS scaffold (Kat → StitchReaperguildOS)
A full 20-layer folder hierarchy (`00_CONTROL` through `19_LEGACY_AND_ARCHIVE`, plus `assets`/`build`/`dist`/`licenses`), built here in Kat from the architecture Tom pasted in from another session. `00_CONTROL` and layers `01`–`11` follow the exact sub-folder breakdowns from that source; `12`–`19` had no breakdown given, so those were proposed and built following the same patterns (flagged as such, not claimed as source material). All currently empty except `08_VERA_BISHOP` (see §1 — now populated). This is **target/aspirational architecture**, not yet-built software — the actual running code is still just the Vera core engine. Logged here so the two don't get confused with each other.

## 1. Vera Bishop (AI companion / chatbot engine)
- **Lives (new):** `Kat/StitchReaperguildOS/08_VERA_BISHOP` — fully migrated and populated. **Lives (original sources):** `asturiaspendergast` → VBProject (`01_Vera_Bishop_Core_Engine` = the tested baseline this was migrated from; `07_VeraOP_NCA_LegitimateBuild_2026` = the legitimate NCA line; `08_VeraGrokHybrid_HYPE_NotFunctional_2025` = explicitly non-functional; `12`–`19_LIVE_v3.1→v4.7` = the live progression), plus large `grok-workspace*.zip` / `V1.zip` / `V2.zip` (mostly >10MB, unopened).
- **State:** core engine (Markov + lexicon mood + learned Q&A, no ML libs) **plus the v5 personality extension, merged and verified working** — not just migrated as-is. Every file renamed to the `Vera_<function>.py` convention, which required fixing every cross-file import to match (renaming breaks imports — caught by actually running the renamed tree, not by inspection). Full details, every bug found and fixed, and the full test list are in `Vera_README.md` at the new location. Short version: `personality_v5.py` depended on a base `personality.py` (OceanTraits, WorkingMemory, Plutchik helpers) that doesn't exist anywhere reachable — exactly the "new file, placeholder, never merged" pattern Tom described. Built the missing pieces from how v5 actually calls them (flagged as new code, not recovered originals), then found and fixed two real bugs in v5's own `__init__` (a construction-order bug and a property-shadowing bug that silently reset affection to 0 on every reload) plus a mid-statement truncation in the integration example. `observation.py`/`test_observation.py` (a separate, more ambitious multi-modal "cognitive platform" contract) needed no merge work — complete and correct as found, 10/10 tests passing, just not wired to anything yet.
- **Companion role:** Vera also appears as an in-world NPC in Stitch Shell (§3) — "Vera panel + CognitiveTrace + production-rule replies." That's the *separate* v4.7 production-rule engine, still locked in unopened zips — not the same as the v5 affect/relationship layer merged here.
- **No longer "not yet reviewed":** all four loose VBProject-root files flagged in the previous entry (`observation.py`, `test_observation.py`, `brain_v5_integration_example.py`, `personality_v5 (1).py`) have now been reviewed, merge-fixed where needed, tested, and migrated.

## 2. QAZ (shell/programming curriculum)
- **Lives:** `asturiaspendergast` → QAZ folders (`MASTER_PLAN_ROADMAP-QAZ_CHARTER.zip` and its `-1` update variants). 26 units total per `SOURCE_MANIFEST.json`. Unit One is `alchamystic`'s root-level "# UNIT ONE- SHELL FOUNDATIONS & SYSTEM HARDENING" doc (with an exact-duplicate "Copy of" — flagged in the original cleanup pass).
- **State:** has its own working code archive organized by language (`02_CODE_ARCHIVE/00_foundation` shell, `02_network` Python, `04_c`, `05_powershell`, `06_stitchreaper`) plus a source ledger and its own GROK_log (see Cross-cutting, below). Not yet reviewed script-by-script.

## 3. StitchReaperOS / Stitch Shell (terminal-styled game)
- **Lives:** `asturiaspendergast` → VBProject → `StitchReaperguildOS_Migration_Package_v1.zip`, `konsole-master.zip` / `terminator-master.zip` (reference terminals), plus large `grok-workspace-13.zip` (51MB, unopened). The *target folder structure* for this now also exists at `Kat/StitchReaperguildOS` (see §0) — not yet populated with this project's actual content.
- **State (per its own GROK_log, most recent entry 2026-09-23):** OS chrome (boot/login/desktop/dock), physics (AABB, rocker joint, wood-bake), a Files explorer navigating an in-game VFS, companion SVGs (Lerk/Repo/LiPo), Vera as a live in-world presence. A parser bug (`??` mixed with `||`) was already found and fixed in the 09-23 session. Canonical: art is 2D anime/cel (no "blob 3D"), Vera is not in character-select.
- **Ties to:** the `stitch` folder in `alchamystic`'s Drive (NetHeartz/StitchReaper logo art, misfiled alongside unrelated school biology images).

## 4. NetHeartz (cyberpunk game/story) & other creative writing
- **Lives:** almost entirely loose at `alchamystic` root. Large cluster: NetHeart/Chrono AU/Wizard of War/Enigmatic Dusk and many more, plus the recursive "Comparison of…BOOK I KNIGHT OF THE KING OF TWILIGHT" doc chain (looks like a compare-tool run repeatedly on its own output) and ~30 tiny 1KB AI-chat-fragment docs from one 2023 session.
- **State:** not reconstructed — flagged in the original cleanup pass as the largest source of near-duplicates and fragments; untouched since.

## 5. Mitosis Amusamentum (biology-analogy story + artbook)
- **Lives:** `alchamystic` (AI SCHOOL, Analogy, root docs) *and* `asturiaspendergast` (a full Master Roadmap, Visual Artbook PDFs through V8, QA-flag docs) — same project, split across both accounts.
- **State:** artbook is in an active preservation-first polish pass (V5→V8), tracked in its own QA-flag markdown files. Not reviewed for code (it's art/story, no scripts).

## 6. Lerk (virtual pet)
- **Lives:** `asturiaspendergast` → VBProject → `skribli/`, `LerkApp-1.zip`.
- **State:** reviewed. `lerk.html` (the actual pet, SVG-based) and the Android WebView wrapper (`MainActivity.kt`, manifest, gradle files) are all clean and complete. **`README.md` inside the zip is corrupted — bad CRC, and the extracted text is visibly scrambled** (e.g. "Fin the AnPK at" for "Find the APK at"). Low priority to fix (docs, not code) but flagged.

## 7. RicHybrid (terminal-ricing project) & misc small utilities
- **Lives:** `asturiaspendergast` root — `ricehybrid.zip` + 4 numbered variants (21–37KB, different sizes so likely real iterations, not exact dupes — not yet diffed), `VeraAI.zip`, a `fixing.zip` (39MB, unopened).
- **State:** not yet reviewed.

## 8. RPG game engine (Python text-adventure)
- **Lives:** `alchamystic` root (loose docs: "# Text-Based RPG - PythonQuest", "Rpg learn pythonbgame with story", scattered class/Avatar code fragments) — separate from the Stitch Shell game. A target folder (`10_RPG`) also now exists at `Kat/StitchReaperguildOS` (see §0), empty.
- **State:** not yet reconstructed.

---

## Cross-cutting: the pre-existing GROK_log system
Found inside `MASTER_PLAN_ROADMAP-QAZ_CHARTER.zip` (`SOURCE_ARCHIVE/GROK_log/`) — **this already is a running project index**, maintained by earlier sessions, with its own `INDEX.md`, dated `sessions/*.md` entries (2026-09-18, 09-20, 09-23), and a "what went wrong, do not repeat" section. This file follows its convention rather than inventing a new one. Likely a fuller/newer copy exists inside `grok-workspace-13.zip` (51MB, unopened this pass).

Also found: `AGENTS.md` inside the same archive is **not Tom's own instructions** — it's a captured system prompt for xAI's "Grok Build" agent, archived as part of a Grok workspace export. Logged for completeness; not something to execute or treat as a rule for this work.

---

## Session log

### 2026-09-26
- Confirmed two-account structure (`alchamystic`, `asturiaspendergast`); flagged tax/legal docs for extra care regardless of account.
- Created `Redundant` (empty, pending direction) and `Kat` (this file's home) at the `asturiaspendergast` root.
- Reviewed smallest zips in size order: `LerkApp-1.zip` (clean except corrupted README) and `MASTER_PLAN_ROADMAP-QAZ_CHARTER.zip` (revealed the existing GROK_log/QAZ structure documented above).

### 2026-09-27 – 2026-10-04
- Evaluated a pasted `StitchReaperguildOS` control-layer architecture: logically sound as a dependency-ordered hierarchy, but flagged as badly out of proportion to the ~2,000 lines of actually-running code that exist. Recommendation was to build the real vertical slice instead of more folders; Tom opted to build the full scaffold first, migrate real content after.
- Built the entire scaffold (§0): all 20 top-level layers, full sub-structure for `00_CONTROL` and `01`–`11` from the pasted source, proposed-and-flagged sub-structure for `12`–`19`.
- Reviewed and merge-fixed the four previously-flagged loose v5 files, then migrated the whole Vera core engine (baseline + v5 merge) into `08_VERA_BISHOP` — see §1 for what that actually involved. Full bug list and test results in `08_VERA_BISHOP/Vera_README.md`.
- Mechanical note: Drive's available tools can rename/move/trash files but can't edit content in place, so every correction here was trash-the-wrong-version-and-reupload, not an in-place patch. Several files were briefly uploaded with stale internal imports (pre-dating the Vera_ rename) and were caught and replaced before this entry was written — if anything in `08_VERA_BISHOP` ever looks like it's importing a non-`Vera_`-prefixed module, that's a sign a similar slip happened and should be fixed the same way.
