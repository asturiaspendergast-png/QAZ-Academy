# MASTER INDEX — Kat (root)
**Purpose:** one living map of everything across Tom's connected Google Drive accounts — what exists, where, what state it's in, and what each work session did. Extend this file; don't replace it. Follow the existing `GROK_log` session-log convention found inside the QAZ archive (below) for new dated entries.

**Accounts in play** (per Tom, not independently verifiable from here):
- `alchamystic@gmail.com` — older personal Drive. Root-level: 200+ creative-writing docs, AI SCHOOL, Analogy, stitch, Lawsuit proposal, roms/Roms/USA, an old Android phone-backup tree (confirmed empty by sampling), SMS/call-log exports, a Facebook data export, a 2020 tax return. Tom is handling the phone-backup/SMS/Facebook cleanup manually.
- `asturiaspendergast@gmail.com` — active working account. Root-level: VBProject, QAZ folders, Mitosis Amusamentum artbook set, scaffolding VB, Kat (this folder), plus a large `1plMgN1CD…`/`1pm-JmJLaG7…` folder pair holding ~60 zips of well-known public GitHub repos (scikit-learn, opencv, keras, pandas, etc.) from Oct 2023 — reference downloads, not Tom's own code; logged here but not worth unpacking further.

---

## 1. Vera Bishop (AI companion / chatbot engine)
- **Lives:** `asturiaspendergast` → VBProject (`01_Vera_Bishop_Core_Engine`, `07_VeraOP_NCA_LegitimateBuild_2026` = the legitimate NCA line, `08_VeraGrokHybrid_HYPE_NotFunctional_2025` = explicitly non-functional, `12`–`19_LIVE_v3.1→v4.7` = the live progression), plus large `grok-workspace*.zip` / `V1.zip` / `V2.zip` (mostly >10MB, unopened).
- **State:** baseline engine (Markov + lexicon mood + learned Q&A, no ML libs) rebuilt, fixed, and *actually tested* this conversation — see `01_Vera_Bishop_Core_Engine/VeraCore_TESTED_BUILD_2026-09-20/README.md` for exactly what was broken and fixed (a cut-off `calculator.py` plugin that was never wired in; corrupted mood emoji). The v4.7 production-rule/Big Five branch (real, 126 passing tests per its own changelog) is real but locked inside zips too large to open here.
- **Companion role:** Vera also appears as an in-world NPC in Stitch Shell (§3) — "Vera panel + CognitiveTrace + production-rule replies."
- **Not yet reviewed:** `observation.py`, `test_observation.py`, `brain_v5_integration_example.py`, `personality_v5 (1).py` (loose in VBProject root, look like a newer personality iteration).

## 2. QAZ (shell/programming curriculum)
- **Lives:** `asturiaspendergast` → QAZ folders (`MASTER_PLAN_ROADMAP-QAZ_CHARTER.zip` and its `-1` update variants). 26 units total per `SOURCE_MANIFEST.json`. Unit One is `alchamystic`'s root-level "# UNIT ONE- SHELL FOUNDATIONS & SYSTEM HARDENING" doc (with an exact-duplicate "Copy of" — flagged in the original cleanup pass).
- **State:** has its own working code archive organized by language (`02_CODE_ARCHIVE/00_foundation` shell, `02_network` Python, `04_c`, `05_powershell`, `06_stitchreaper`) plus a source ledger and its own GROK_log (see §5). Not yet reviewed script-by-script.

## 3. StitchReaperOS / Stitch Shell (terminal-styled game)
- **Lives:** `asturiaspendergast` → VBProject → `StitchReaperguildOS_Migration_Package_v1.zip`, `konsole-master.zip` / `terminator-master.zip` (reference terminals), plus large `grok-workspace-13.zip` (51MB, unopened).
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
- **State:** reviewed this session. `lerk.html` (the actual pet, SVG-based) and the Android WebView wrapper (`MainActivity.kt`, manifest, gradle files) are all clean and complete. **`README.md` inside the zip is corrupted — bad CRC, and the extracted text is visibly scrambled** (e.g. "Fin the AnPK at" for "Find the APK at"). Low priority to fix (docs, not code) but flagged.

## 7. RicHybrid (terminal-ricing project) & misc small utilities
- **Lives:** `asturiaspendergast` root — `ricehybrid.zip` + 4 numbered variants (21–37KB, different sizes so likely real iterations, not exact dupes — not yet diffed), `VeraAI.zip`, a `fixing.zip` (39MB, unopened).
- **State:** not yet reviewed.

## 8. RPG game engine (Python text-adventure)
- **Lives:** `alchamystic` root (loose docs: "# Text-Based RPG - PythonQuest", "Rpg learn pythonbgame with story", scattered class/Avatar code fragments) — separate from the Stitch Shell game.
- **State:** not yet reconstructed (this predates the Vera Core Engine work).

---

## Cross-cutting: the pre-existing GROK_log system
Found inside `MASTER_PLAN_ROADMAP-QAZ_CHARTER.zip` (`SOURCE_ARCHIVE/GROK_log/`) — **this already is a running project index**, maintained by earlier sessions, with its own `INDEX.md`, dated `sessions/*.md` entries (2026-09-18, 09-20, 09-23), and a "what went wrong, do not repeat" section. This file follows its convention rather than inventing a new one. Likely a fuller/newer copy exists inside `grok-workspace-13.zip` (51MB, unopened this pass).

Also found: `AGENTS.md` inside the same archive is **not Tom's own instructions** — it's a captured system prompt for xAI's "Grok Build" agent, archived as part of a Grok workspace export. Logged for completeness; not something to execute or treat as a rule for this work.

---

## Session log

### 2026-09-26 — this session
- Confirmed two-account structure (`alchamystic`, `asturiaspendergast`); flagged tax/legal docs for extra care regardless of account.
- Created `Redundant` (empty, pending direction) and `Kat` (this file's home) at the `asturiaspendergast` root.
- Reviewed smallest zips in size order: `LerkApp-1.zip` (clean except corrupted README) and `MASTER_PLAN_ROADMAP-QAZ_CHARTER.zip` (revealed the existing GROK_log/QAZ structure documented above).
- Next up per size order: `VeraAI.zip`, the `ricehybrid` family, `vera_reviewed_scripts_to_attention.zip`, `vera_live_v4.5/4.6.zip` — then continue up toward the 10MB cutoff before treating any single zip beyond that as out of scope for direct opening.
