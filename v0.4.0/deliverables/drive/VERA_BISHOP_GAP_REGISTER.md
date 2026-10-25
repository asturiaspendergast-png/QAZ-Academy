# VERA BISHOP — gap register

**2026-10-24 · what the source claimed, what now exists, what is still missing**

Each row is a gap that was preventing the project from closing. Status is one of
**closed** (built and tested), **seamed** (the boundary exists, the thing behind
it does not), **open** (real work still owed), **blocked** (needs an asset or a
device only you can supply).

## A. Runtime gaps

| # | Gap as it appeared in the archive | Status | Where it now lives |
|---|---|---|---|
| A1 | Eighty-plus scripts with no single entry point; nothing ran end to end | **closed** | `trunk/loop.py`, `leaves/headless.py` |
| A2 | Five senses described as "similar code, different phases" but never unified | **closed** | `branches/perception/organ.py` + five organs + `big_five.py` |
| A3 | Möbius logic referenced everywhere, implemented nowhere as a circuit | **closed** | `branches/cognition/mobius.py` (duals, two passes, conflicts) |
| A4 | Memory described as "magic codex" with no store behind the name | **closed** | `branches/memory/codex_bridge.py` → vendored `veracodex` |
| A5 | Avatar: no path from a decision to a character moving | **closed** | `expression/avatar.py` → `limbs/godot_bridge.py` → `vera_bridge.gd` |
| A6 | Sandbox "playground" with no world model | **closed** | `sandbox/world.py` (world, map graph, life grid) |
| A7 | No invariants — rules lived in prose across documents | **closed** | `root/laws.py`; each law has a test in `tests/test_laws.py` |
| A8 | "Big 5 senses" ambiguous with Big Five personality | **closed** as terminology | senses = `BigFive` organ; personality = OCEAN in `affect/personality.py`; both documented so they stop colliding |
| A9 | Attention/appraisal/learning/reinforcement scattered or absent | **closed** | `cognition/attention.py`, `cognition/appraisal.py`, `learning/reinforcement.py` |
| A10 | Language output would be hallucination-prone if an LLM were bolted on | **seamed** | `expression/voice.py` builds template speech from real percepts and mood |

## B. Asset and host gaps

| # | Gap | Status | Notes |
|---|---|---|---|
| B1 | 82 MB APK not rebuilt against the current tree | **blocked** | needs the Godot export + the bridge node; the protocol half is tested |
| B2 | Pastel RPG / ArcaneWardrobeRPG `AnimationTree` conditions not authored | **closed for the placeholder rig** | `limbs/godot_project/main.tscn` declares all seven conditions (`idle walk look talk reach drink rest`) with one looping animation each. Replacing the capsule with the real character means authoring those same seven animations over its skeleton — the names are fixed |
| B3 | Subtitle label for speech not present in the RPG HUD | **closed for the placeholder rig** | `main.tscn` carries a `Label` in group `vera_subtitle`; the live run received real speech text. The RPG HUD needs the same group on its own label |
| B4 | Grok RPG/particle physics notes never implemented | **open** | belongs in the engine (`10_RPG`), triggered from `ActionResult` — not in `branches/` |
| B5 | Real camera / microphone / accelerometer / chemical sensors | **open** | every organ reads the sandbox; implement `SensePort` and nothing else changes |
| B6 | Godot side never executed here | **closed** | run under Godot 4.3 headless against the Python server: body moved, conditions changed, subtitle filled, 151 arrivals returned. Evidence in section B2 below |
| B7 | Android host capabilities unprobed on a real device | **seamed** | `limbs/android.py` reports what it finds instead of assuming |

### B2. Godot wiring evidence (2026-10-24)

`python -m vera_bishop.tools.godot_live_check --ticks 220` starts the loopback
bridge, launches `limbs/godot_project` under `Godot_v4.3-stable` with
`--headless`, runs Vera for 220 ticks, and reads the scene's own probe output.
Observed in that run:

* 220 frames sent, 154 replies, all of them arrivals — the socket round trip works.
* poses observed to change: `walk -> look -> idle`, more than once each.
* avatar position changed by 1.99 units in the Godot scene.
* subtitle received `I can see the cat, I can see the lamp and I can see the window_frame.`
  — built by `voice.py` from the percepts that caused the SPEAK intent.
* all seven conditions reported present: `idle walk talk look reach drink rest`.

Two defects were found by running it rather than reading it, and both are
fixed: the GDScript could not parse under Godot 4.3 (`inference_on_variant` is
an error) and the receiver handled only four of the seven ops Python emits
(`explore`, `touch`, `consume` were answered `ok:false`). The state machine also
began parked on `Start`, so the bridge now starts it at `idle` on `_ready`.

The static half lives in `tests/test_godot_scene.py` (11 tests): NodePath
resolution, condition names, animation names, subtitle group, every referenced
script on disk, and op coverage.

## C. The archive merge (the big one)

The old collection — memory store, retrieval, contradictions, semantics,
planning, prediction, metacognition, roughly 210 scripts across many folders —
is **not** merged. It was not renamed into place either, because most of it
duplicates what `veracodex` already does correctly and the rest needs to be
classified one file at a time.

The merge is a defined job now, not a mystery:

1. classify each old module against the seven branches (does it perceive,
   appraise, remember, decide, express, learn — or is it a limb?);
2. if `veracodex` already covers it (persistence, revisions, hashing,
   retrieval, contradictions), **drop the duplicate** and note it in the merge
   log;
3. otherwise implement it behind the matching `bark/ports.py` interface and add
   a test to `tests/`;
4. anything that only makes sense with a network, a model download or a GUI
   stays out — Law L7 forbids network imports in branches.

Estimated: 3 passes, ~1 per branch cluster, each ending in green tests. Nothing
gets moved until it passes.

## D. Structural gaps in the Drive tree

| # | Gap | Status |
|---|---|---|
| D1 | Book/novel storage existed under four names (`BOOK_NOVEL`, `Found some book novels`, `Possible books a thesis materials`, `Home for my books`) | **closed** — the first three moved into `01_ANDROID_HOST/storage/BOOKS_AND_NOVELS`; `Home for my books` was already inside it |
| D2 | QAZ curriculum lived inside `Kat`, not under `StitchReaperguildOS` | **closed** — `QAZ` now at `StitchReaperguildOS/20_QAZ_ACADEMY` |
| D3 | Empty `QAZ folder` left at Drive root | **closed** — retired into `19_LEGACY_AND_ARCHIVE` (kept, not deleted) |
| D4 | OS layer numbering stopped before the new layers | **closed** — `19_LEGACY_AND_ARCHIVE`, `20_QAZ_ACADEMY` added |
| D5 | `08_VERA_BISHOP` still carries older numbered folders (`01_core_engine` … `07_quarantine_nonfunctional`) beside `10_LIVING_TREE` | **open** — needs a per-folder decision; do not bulk-move until each is classified (they may hold the unmerged archive in C) |
| D6 | Two files named `KAT_ADDENDUM_4_QAZ_CURRICULUM_DUPLICATION_AND_MISPLACEMENT.md` | **open** — same name, different ids; compare before retiring one |
| D7 | Folder renames avoided deliberately | **note** — a rename attempt in this workspace previously returned success while trashing the target; all consolidation here was done with moves, which are recoverable by moving back |

## E. What "finished" means from here

One thing is blocking "on screen" rather than "headless", and one is blocking
completeness:

1. **The real character** — the rig, meshes and seven real animations from the
   ArcaneWardrobeRPG, dropped into `main.tscn` under the names the bridge
   already drives. The wiring, the conditions and the round trip no longer need
   any work.
2. **The archive merge** — so no old script is orphaned and no behaviour is
   lost. It is mechanical now that the interfaces and the tests exist.

Everything else on this register is either telemetry, asset work, or a hardware
adapter behind a port that is already defined.
