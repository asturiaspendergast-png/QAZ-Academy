# Workspace 5 — Unified Filesystem Organization
**Date:** 2026-09-18  
**Location:** `GROK_log/docs/`  

**Purpose:** One hierarchical listing for **future Workspace 5**: all scaffolding from VBProject (Drive), local artifacts, GROK_log markdown, zips/rars, and what moves where.

---

## 1. Current state (summary)

### Local (`/home/workdir/artifacts/`)
| Path | Role |
|------|------|
| `GROK_log/` | Canonical docs + session log (keep as source of truth) |
| `GROK_log/docs/*.md` | 25 research/spec docs |
| `GROK_log/sessions/` | Session chronology |
| `review/` | Stale copies of some docs (can archive) |
| `workspace4/` | Extracted Workspace 4 source (os/, vera/, game/) |
| `terminals_src/konsole/` | Unpacked Konsole source |
| `grok-workspace-4.zip` | WS4 archive |
| `konsole-master.zip` | Terminal research |
| `terminator-master.zip` | Terminal research |

### Drive — `VBProject/` (numbered scaffolding — already hierarchical)
```
00_EARLIEST_ORIGIN_Aug2023
01_Vera_Bishop_Core_Engine
02_NetHeartz_Game_CyberpunkFF
03_NetHeartz_Story_Worldbuilding
04_Vera_Minigames
05_AI_LLM_Reference_Docs
06_Legacy_Drafts_2023_ToReview
07_VeraOP_NCA_LegitimateBuild_2026
08_VeraGrokHybrid_HYPE_NotFunctional_2025
09_VeraBishopAI_AltMemoryArchitecture
10_MASTER_ARCHITECTURE_AND_CODE_IMPROVEMENTS_v2
11_Subconscious_Loop_NCA_ThoughtLattice_v3
12_LIVE_MERGED_RUNNABLE_VERA_v3.1
13_LIVE_MERGED_v4_MultiTurn_Reactivity_Tests
14_LIVE_v4.2_Database_Upgrades
15_LIVE_v4.3_FULL_30ITEM_PASS
16_LIVE_v4.4_AuditFixes_2DMoodModel
17_LIVE_v4.5_BootSequence_RoomView_RiceHybridBlueprint
18_LIVE_v4.6_Personality_Expansion_...
19_LIVE_v4.7_Brain_Expansion_ProductionRuleEngine
skribli/                    ← Lerk companion
+ loose zips/html/py/pdf at VBProject root
```

### Drive — loose archives (need homes)
| File | Suggested home in WS5 |
|------|------------------------|
| `grok-workspace.zip` / `grok-workspace-3.zip` / `grok-workspace-4.zip` | `archives/workspaces/` |
| `konsole-master.zip` | `archives/terminals/` |
| `terminator-master.zip` | `archives/terminals/` |
| `mempalace-develop.zip` | `archives/vera_related/` |
| `triton-main.zip` | `archives/vendor/` (or omit if unused) |
| `Python-3.14.7.tar.xz` | `archives/vendor/` |
| `rebuilt.exp.rar` (~496 MB) | `archives/large_dumps/` — **inspect before promote** |
| `LerkApp-1.zip`, `lerk.html` | `art/companions/Lerk/` |
| `ricehybrid*.zip` | `archives/experiments/ricehybrid/` |
| `Vera_Long_Horizon_*.zip`, `vera_reviewed_scripts_*.zip` | `archives/vera_related/` |
| `fixing.zip` (Drive root) | `archives/misc/` or delete if unrelated |
| Duplicate PDFs (core_types, roadmap) | Keep one under `docs/vera/`; dedupe |

---

## 2. Target tree — Workspace 5 (canonical)

Everything lives under one root. Names prefer clarity over history numbers; VB numbered folders become **archives** with pointers from live code.

```text
Workspace5/                          ← root (repo or Drive mirror)
│
├── README.md                        ← “Start here: schema, art, terminal, Vera”
├── LICENSE
│
├── GROK_log/                        ← MOVE entire current GROK_log here (unchanged)
│   ├── INDEX.md
│   ├── README.md
│   ├── docs/                        ← all research .md (already organized)
│   ├── sessions/
│   └── archives/                    ← optional frozen snapshots of logs
│
├── docs/                            ← project-facing docs (short pointers into GROK_log)
│   ├── ARCHITECTURE.md              ← link object schema + Vera + terminal
│   ├── ART_DIRECTION.md             ← link STITCH_SHELL_ART_DIRECTION…
│   └── ENGINE_DECISION.md           ← link UE5/Godot/Unity comparisons
│
├── art/                             ← Art_Reference (create for real)
│   ├── 00_README.md
│   ├── palettes/
│   ├── characters/
│   │   ├── Asturias/
│   │   ├── Kronos_Bar_NPCs/
│   │   └── Vera_presentation/
│   ├── companions/
│   │   ├── Lerk/                    ← lerk.html, LerkApp-1.zip extracted
│   │   ├── Repo/
│   │   └── LiPo_holodrive/
│   ├── environments/
│   ├── props_materials/
│   └── ui_chrome/                   ← refined-ui snapshots from WS4
│
├── src/                             ← LIVE code (from workspace4 + cleaned)
│   ├── os/                          ← StitchReaperOS (from WS4 src/os)
│   ├── terminal/                    ← StitchReaper Terminal (rename from stitchterm)
│   ├── game/                        ← world, objects, save
│   ├── vera/                        ← TS bridge / runtime hooks
│   └── shared/                      ← object schema types, verbs
│
├── vera_core/                       ← Python cognitive stack (from LIVE_v4.x + ThoughtLattice)
│   ├── thought_lattice/
│   ├── cognitive_regions/
│   ├── production_rules/
│   └── tests/
│
├── engines/                         ← optional native clients (empty until chosen)
│   ├── godot/                       ← primary 2D candidate
│   ├── unity/                       ← if mobile/console needed
│   └── unreal/                      ← if cinema/Chaos needed
│
├── research_terminals/              ← unpacked reference only (not runtime)
│   ├── konsole/                     ← from konsole-master.zip
│   └── terminator/                  ← from terminator-master.zip
│
├── archives/                        ← immutable history — do not edit as live code
│   ├── workspaces/
│   │   ├── grok-workspace-1-or-2/   ← from large grok-workspace.zip if distinct
│   │   ├── grok-workspace-3.zip
│   │   └── grok-workspace-4.zip
│   ├── vbproject_numbered/          ← soft-links or copies of Drive 00–19
│   │   ├── 00_EARLIEST_ORIGIN_Aug2023/
│   │   ├── …
│   │   └── 19_LIVE_v4.7_.../
│   ├── vera_related/
│   │   ├── mempalace-develop.zip
│   │   ├── Vera_Long_Horizon_*.zip
│   │   └── vera_reviewed_scripts_*.zip
│   ├── terminals/
│   │   ├── konsole-master.zip
│   │   └── terminator-master.zip
│   ├── experiments/
│   │   └── ricehybrid/
│   ├── large_dumps/
│   │   └── rebuilt.exp.rar          ← quarantine until catalogued
│   ├── vendor/
│   │   ├── Python-*.tar.xz
│   │   └── triton-main.zip
│   └── misc/
│
└── tools/                           ← scripts for migrate, dedupe, SVGO, bake textures
    ├── migrate_from_ws4.sh
    └── inventory.md
```

---

## 3. Move map (what → where)

| From (current) | To (Workspace5) | Notes |
|----------------|-----------------|--------|
| `artifacts/GROK_log/**` | `Workspace5/GROK_log/**` | Keep intact; already canonical |
| `artifacts/workspace4/src/**` | `Workspace5/src/**` | Live TS; rename terminal display strings to StitchReaper |
| `artifacts/workspace4/.grok/skills/design-ui/references/**` | `Workspace5/art/ui_chrome/` + keep skills if needed | refined-ui is art/chrome source |
| `artifacts/terminals_src/konsole/**` | `Workspace5/research_terminals/konsole/` | Reference only |
| `artifacts/*.zip` (konsole, terminator, ws4) | `Workspace5/archives/...` | Don’t leave zips at root |
| `artifacts/review/**` | `Workspace5/archives/misc/review_duplicates/` or delete | Superseded by GROK_log |
| Drive `VBProject/00`–`19` | `archives/vbproject_numbered/` (or remain on Drive with README pointer) | Numbered history preserved |
| Drive `skribli/` + `lerk.html` + `LerkApp-1.zip` | `art/companions/Lerk/` | Living companion reference |
| Drive LIVE_v4.x Python | Extract best of 16–19 → `vera_core/` | Prefer latest passing LIVE |
| `rebuilt.exp.rar` | `archives/large_dumps/` only | Do not unpack into `src` until reviewed |
| Duplicate PDFs / placeholder trackers | One copy under `docs/` or `archives/vera_related/` | Dedupe |

---

## 4. Hierarchy principles (Workspace 5 rules)

1. **Live code only in `src/` and `vera_core/`** — never edit inside `archives/`.  
2. **GROK_log remains the research brain** — specs point to it; don’t fork conflicting .md trees.  
3. **Art_Reference (`art/`) is mandatory** before new character work.  
4. **Numbered VB folders (00–19) are history**, not the app structure.  
5. **One terminal name:** StitchReaper Terminal (Reaper / Guild Terminal) in UI strings.  
6. **Engines optional** — empty dirs until a platform decision; schema lives in `src/shared/`.  
7. **Large/unknown archives quarantine** (`large_dumps/`) until inventoried.

---

## 5. Suggested first migration order

1. Create `Workspace5/` skeleton (folders above).  
2. Copy `GROK_log` → `Workspace5/GROK_log`.  
3. Copy `workspace4/src` → `Workspace5/src`; apply StitchReaper naming in display strings.  
4. Place zips into `archives/` per table.  
5. Extract Lerk into `art/companions/Lerk/`.  
6. Point README at `GROK_log/INDEX.md` + object schema doc.  
7. Leave Drive `00`–`19` in place or mirror to `archives/vbproject_numbered`; do not flatten into `src`.  
8. Quarantine `rebuilt.exp.rar`.

---

## 6. GROK_log doc index (already in place — stay under GROK_log/docs)

All current research markdown remains listed in `GROK_log/INDEX.md` (cel, SVG, terminal, Vera, authorship, engines, art direction, etc.). No need to scatter them into `src/`.

---

*This is the Workspace 5 filesystem plan: one tree, live vs archive, art and schema first, VB numbered history preserved but not mixed into runtime paths.*
