# Workspace 5 Hierarchy — Reference & Scaffold Guide
**Compiled:** 2026-09-23
**Author:** Claude (Anthropic)
**Source:** `WORKSPACE_5_FILESYSTEM_ORGANIZATION.md` (this folder, dated 2026-09-18) — this doc extracts just the target hierarchy from that charter into one clean reference, and pairs it with a runnable scaffolder.

**This is not a migration.** Nothing has been moved. This is the folder structure to build fresh in the repository you're building, and/or to bootstrap bare-metal from your terminal later.

**One deviation from the original charter:** `GROK_log/docs/` below reflects the topic subfolders (`architecture`, `engine_decisions`, `art_rendering`, `stitch_shell_terminal`, `vera_cognitive`) that the real `GROK_log` has actually grown into as of 2026-09-23, rather than the charter's original flat `docs/*.md` assumption. Everything else matches the charter's target tree (§2) as written.

---

## How to use this

A companion script, `scaffold_workspace5.py`, creates every folder below as an empty directory (no placeholder files) and writes one generated `FOLDER_GUIDE.md` at the root explaining each folder — same content as this doc, in script-generated form.

```
python3 scaffold_workspace5.py [target_dir]
```

`target_dir` defaults to `./Workspace5`. Safe to re-run — it never overwrites or touches existing folders.

---

## The hierarchy

```
Workspace5/
├── GROK_log/                         Canonical documentation hub — source of truth for research
│   ├── docs/                         All research & spec markdown, by topic
│   │   ├── architecture/             Object/schema design, engine premise, cross-system architecture
│   │   ├── engine_decisions/         Engine comparisons and choices (Godot/Unity/Unreal)
│   │   ├── art_rendering/            Art-direction lock, cel/SVG/procedural-texture research, boot-screen reference
│   │   ├── stitch_shell_terminal/    Terminal spec, hybrid-terminal research, naming decisions
│   │   └── vera_cognitive/           ThoughtLattice, VFS spatial memory, production-rule explainability
│   ├── sessions/                     One dated file per work session
│   └── archives/                     Frozen snapshots of the docs themselves — never edited as live
│
├── docs/                             Short project-facing pointers (ARCHITECTURE.md, ART_DIRECTION.md, ENGINE_DECISION.md) into GROK_log
│
├── art/                              Art_Reference root — check before any new character/UI work
│   ├── palettes/                     Locked color palettes
│   ├── characters/                   Reference sheets per character/NPC group
│   │   ├── Asturias/
│   │   ├── Kronos_Bar_NPCs/
│   │   └── Vera_presentation/
│   ├── companions/                   One subfolder per companion
│   │   ├── Lerk/
│   │   ├── Repo/
│   │   └── LiPo_holodrive/
│   ├── environments/                 Background/environment art reference
│   ├── props_materials/              Object and material reference (non-character)
│   └── ui_chrome/                    refined-ui tokens + the prismatic boot-screen exception
│
├── src/                               Live application code
│   ├── os/                           StitchReaperOS
│   ├── terminal/                     StitchReaper Terminal
│   ├── game/                         World, objects, save system
│   ├── vera/                         TS bridge / runtime hooks into Vera
│   └── shared/                       Shared object-schema types and verbs
│
├── vera_core/                        Vera's Python cognitive stack (separate runtime from src/)
│   ├── thought_lattice/              The cellular-automaton concept-diffusion grid
│   ├── cognitive_regions/            Auditory/visual/logic/imagination/memory processors
│   ├── production_rules/             Explainable production-rule engine
│   └── tests/
│
├── engines/                          Optional native clients — empty until a platform is chosen
│   ├── godot/                        Primary 2D candidate
│   ├── unity/                        Mobile/console candidate
│   └── unreal/                       Cinematic/Chaos-physics candidate
│
├── research_terminals/               Unpacked third-party terminal source — reference only, never runtime
│   ├── konsole/
│   └── terminator/
│
├── archives/                         Immutable history — never edit as if live
│   ├── workspaces/                   Old grok-workspace-*.zip snapshots
│   ├── vbproject_numbered/           Mirrors/pointers to Drive VBProject 00-19
│   ├── vera_related/                 Superseded Vera experiments and script dumps
│   ├── terminals/                    Terminal research archives once no longer unpacked
│   ├── experiments/
│   │   └── ricehybrid/               The ricehybrid experiment
│   ├── large_dumps/                  Large, uninventoried archives — quarantined until catalogued
│   ├── vendor/                       Third-party runtime deps kept as archives
│   └── misc/
│
└── tools/                            Repo-maintenance scripts (migration, dedupe, SVGO, texture baking) — scaffold_workspace5.py belongs here once run
```

## Hierarchy principles (from the charter, unchanged)

1. Live code only in `src/` and `vera_core/` — never edit inside `archives/`.
2. `GROK_log` remains the research brain — specs point to it; don't fork a competing `.md` tree.
3. `art/` (Art_Reference) is mandatory to check before new character work.
4. Numbered VB folders (00–19, on Drive) are history, not the live app structure.
5. One terminal name in UI strings: StitchReaper Terminal (Reaper / Guild Terminal).
6. `engines/` stays empty until a platform decision; schema lives in `src/shared/`.
7. Large/unknown archives get quarantined in `archives/large_dumps/` until inventoried.
