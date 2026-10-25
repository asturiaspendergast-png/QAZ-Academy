# VERA BISHOP — canonical architecture

**Version 1.0.0 · 2026-10-24 · status: running, tested, not yet wired into the RPG build**

This is the document that ends the "what goes where" question. Every script you
have belongs to exactly one of six layers, and the layer decides what it is
allowed to know. If a new script does not fit a layer, it is not a Vera script
— it is an asset, a document, or a host adapter.

Source of truth: `08_VERA_BISHOP/10_LIVING_TREE/` (mirror of the `vera_bishop/`
package). It runs with the standard library only:

```
python -m vera_bishop.leaves.headless --ticks 60      # 60 ticks, no renderer
python -m vera_bishop.leaves.terminal_demo --ticks 20 # watch her think
python -m vera_bishop.limbs.godot_server --ticks 300  # drive the Godot avatar
python -m unittest discover -s vera_bishop/tests -t . # 58 tests, all pass
```

71 Python files, 6,403 lines, 58 tests, zero third-party dependencies, one
loopback socket to the renderer. That is the whole runtime.

---

## 1. The tree is an import graph, not a metaphor

| Layer | Contains | May know about | May **not** do |
|---|---|---|---|
| **root** | `identity.py`, `laws.py`, `manifest.py` | nothing above it | import a branch; change at runtime |
| **bark** | `contracts.py`, `ports.py`, `errors.py` | root only | contain logic — it is types and interfaces |
| **trunk** | `bus.py`, `kernel.py`, `loop.py` | root, bark, branches | decide anything itself |
| **branches** | perception, cognition, memory, affect, learning, expression, action | bark contracts only | import each other; touch the world directly |
| **sandbox** | `world.py` — world, map graph, life grid | bark only | render |
| **limbs** | Godot bridge, GDScript, terminal, Android probe | bark, sandbox | think |
| **leaves** | `headless.py`, `terminal_demo.py` | everything | contain logic |

Three rules make this enforceable rather than decorative:

1. **Branches never import branches.** They exchange `bark/contracts.py` objects
   and publish on the trunk bus. That is why the five senses can be five
   similar files without being five copies of the same file.
2. **Only the trunk orders work.** `loop.py` is the single place where the
   sequence is fixed. Any subsystem that wants to "also run" goes on the bus,
   not into another subsystem.
3. **`root/manifest.py` verifies the tree.** It imports every named part and
   fails loudly if a layer is missing. A tree that cannot be walked is not a
   tree; `tests/test_laws.py` walks it.

Rule of thumb for new code: *if it perceives, appraise, remembers, decides,
expresses or learns — it is a branch. If it talks to a body, a shell or an OS —
it is a limb. If it is a starting point — it is a leaf.*

---

## 2. One tick, in order

`trunk/loop.py:VeraLoop.tick()` is the whole system in 250 lines. Order is the
design, and each step has one owner:

| # | Step | Owner | Output |
|---|---|---|---|
| 1 | perceive | `BigFive` → five organs | `PerceptSet` with per-sense phase traces |
| 2 | attend | `Attention.select` | focus list + rejected list (bounded) |
| 3 | verify | `MobiusCircuit.verify` | `forward`, `reverse`, status |
| 4 | appraise | `appraise()` | valence, arousal, threat, novelty |
| 5 | habituate | `VeraLoop._habituate` | exposure decay (×0.97/tick) |
| 6 | absorb | `LifeGrid.absorb/step` | churn — a visible load trace |
| 7 | recall | `MemoryPort.recall` | ≤3 codex hits |
| 8 | decide | `Executive.decide` | exactly one `Intent` |
| 9 | act | `AvatarController.execute` | `ActionResult` + protocol frame |
| 10 | reinforce | `Reinforcement.observe` | reliability per action |
| 11 | write | codex bridge + working memory | verbatim, provenance-tagged |
| 12 | advance | `World.advance` | clock, body state, energy |

Nothing acts before it is appraised. Nothing is written before it is
perceived. Nothing is called verified until it has been round the strip twice.
`TickReport` captures all twelve steps plus `elapsed_ms`, so a tick is
replayable evidence rather than a log line.

**A tick never does two things.** One intent per tick is Law L2, and it is the
reason the avatar looks deliberate instead of twitchy.

---

## 3. The Big Five: one organ, five phase sets

`branches/perception/organ.py` defines four phases — **transduce →
normalize → attend → encode** — and each sense file supplies different numbers
inside them. This is exactly the "similar scripts, different processing steps"
idea, made executable.

| Sense | Phase difference that matters | What it feeds |
|---|---|---|
| **Sight** | keeps spatial coords; contrast-weighted salience | navigation, avatar look target |
| **Hearing** | only temporal sense; separates voice from noise | speech routing, social presence |
| **Touch** | repeats normalize; longer trace | sharpness → danger evidence |
| **Scent** | drops space; concentration + persistence trend | "fading" is a feature, not a smell |
| **Taste** | must be invited; transduces nothing unprompted | consumed objects only |

`big_five.py` fuses them and isolates failure: if one organ raises, its
percepts are dropped, the reason is recorded in `PerceptSet.skipped`, and the
other four carry the tick. Law L1 guarantees every surviving percept still
carries the trace of the phases that produced it, so a fused percept can always
be traced back to sight or hearing.

This is the layer that makes the senses feel "real time": fusion happens once
per tick against a shared clock, not per callback.

---

## 4. Möbius logic: the strip, twice

`branches/cognition/mobius.py`.

A Boolean operator's **dual** is `F*(x) = ¬F(¬x)`:

| gate | dual |
|---|---|
| AND | OR |
| NAND | NOR |
| OR | AND |
| NOR | NAND |
| XOR | **XNOR** |
| XNOR | XOR |

Two traversals are the identity (`DUALS[DUALS[op]] == op`), so the circuit's
*shape* is invariant across a round trip and the only thing that can change is
the evidence carried into it. That is the whole trick, and it is why the model
is Möbius and not just "run it twice":

* **forward pass** — evaluate the circuit on this tick's evidence.
* **reverse pass** — re-evaluate the same circuit on the *previous* tick's
  evidence.
* agree → `VERIFIED`; no prior evidence → `PROVISIONAL`; disagree →
  `CONFLICTED`.

A conflicted claim can never drive an action (`Executive` refuses it) and is
written into the codex as an unresolved contradiction — it is not smoothed
away. The dual is computed every tick and reported as a refutation view; it
does not decide status, and the code says so in a comment because that
distinction is easy to get wrong (an earlier draft of this model claimed XOR
was self-dual; the test caught it).

---

## 5. Magic codex: memory she cannot silently rewrite

`branches/memory/codex_bridge.py` is a thin `MemoryPort` implementation over
the vendored `veracodex` engine (Codex Möbius 0.1.0). It was already solved —
persistence, revisions, content hashing, provenance, contradiction sets, mana
budgets, wards — so Vera delegates to it instead of growing a second memory
system. That duplication is precisely how the project got lost before.

Written per tick, verbatim, never summarised:

* top-N attended percepts (`remember_percept`)
* the action and its observed result (`procedural`)
* contradictions (`remember_contradiction`)
* working-memory evictions (`working`)

**Working memory** (`branches/memory/working.py`) is the only lossy store: it
is small, weighted, tick-stamped, and everything it drops is written to the
codex on the way out. So nothing is lost, only demoted.

Law L4: content is stored unmodified with provenance. Law L5: caps are
constructor arguments and are asserted. There is no "consolidate memories"
function, by design — consolidation is where an agent starts lying to itself.

---

## 6. Sandbox: the world, the map, the life grid

`sandbox/world.py`

* **World** — objects with affordances (a cat can be approached, a cup can be
  drunk, a knife is sharp). `World.bind(body)` attaches her body; `apply()`
  resolves consume/touch.
* **MapGraph** — rooms joined by doors. She knows a room exists before she is
  in it, and fleeing uses the graph instead of reversing into a wall. This is
  the "map-like design" you were reaching for: the map is *knowledge*, not
  scenery.
* **LifeGrid** — Conway's Game of Life seeded by what she attended to. Churn
  (births + deaths per generation) is reported as `life.activity`. It is
  **telemetry**, labelled as telemetry: a visible measure of how much new
  information is being absorbed. It is not a claim that she thinks in cellular
  automata.

That layering matters: map = spatial memory, life grid = load meter, world =
affordances. Three different jobs that were previously one vague "game of life
engine".

---

## 7. The avatar: yes, she can move it

The chain, end to end:

```
Executive (Intent: MOVE/WALK_TO/LOOK/SPEAK/REST)
   → AvatarController.execute(intent, body)     branches/expression/avatar.py
   → protocol frame (dict)                       expression/avatar.py
   → TCP 127.0.0.1:8765, newline JSON            limbs/godot_bridge.py
   → vera_bridge.gd (Node in the RPG scene)      limbs/vera_bridge.gd
   → CharacterBody3D position + AnimationTree
   → reply {"ok":true,"x":..,"y":..,"arrived":true}
   → arrival recorded in ActionResult and the codex
```

**Movement model.** The sandbox is 2-D `(x, y)`; Godot is 3-D, so her `y`
becomes Godot's `z`. `AvatarController` integrates a kinematic step toward the
target at `intent.speed`, emits `move` frames, and marks arrival within
`ARRIVAL_EPSILON`. The GDScript interpolates the rest per frame at
`_speed * delta`, turns smoothly with `lerp_angle`, and only then reports
arrival — so the reply describes the *body*, not the plan. That round trip is
what makes it "she moves it" rather than "a script plays a walk cycle".

**VTuber vocabulary, mapped to this tree.** The terminology you were looking
for, and where each lives:

| VTuber term | Here | Notes |
|---|---|---|
| rig / model | the ArcaneWardrobeRPG `CharacterBody3D` | she does not own the mesh |
| tracking | *replaced* by perception + intent | no face cam, no mocap |
| expression / pose state | `AnimationTree` conditions | `idle walk look talk reach drink rest` |
| lip sync | `_speak()` + `vera_subtitle` label group | template text from real percepts |
| idle behaviour | `REST` intent when energy/novelty is low | comes from appraisal, not a timer |
| gaze / look-at | `LOOK` intent with `facing` | sight supplies the bearing |
| locomotion | `MOVE`/`WALK_TO` intent | map graph supplies the route |
| presence | avatar node in the world scene | one process, one body |

The important inversion: a VTuber is driven by a human's body. Vera is driven
by her own percepts, appraisal and one decision per tick. The renderer is
downstream of cognition, never upstream.

**What the Godot side now has.** `limbs/godot_project/` is a real project: a
`CharacterBody3D` avatar, seven placeholder animations with the exact names
above, an `AnimationTree` state machine declaring those seven as advance
conditions, a `Label` in group `vera_subtitle`, and the bridge attached with
`character_path` resolving. It has been run headless against the Python server
(`tools/godot_live_check.py`): body moved 1.99 units, poses changed through
walk/look/idle, the subtitle filled from percepts, and 154 arrivals returned.
Swapping in the ArcaneWardrobeRPG character is asset work only — the seven
names and the wiring are already fixed.

---

## 8. How the RPG and the APK plug in

Three supported layouts, one protocol:

1. **Desktop Godot + Python** — Godot editor runs the `ArcaneWardrobeRPG`
   scene, `python -m vera_bishop.limbs.godot_server` runs her brain, loopback
   `8765`. This is the development loop.
2. **Android export + Termux** — the APK is the body, Termux runs CPython and
   the same module. `127.0.0.1:8765` is still loopback *on the device*, so no
   networking permission, no server, no pairing. `limbs/android.py` reports
   what the host can actually do (sensors, storage, Termux paths) instead of
   pretending.
3. **Headless** — `leaves/headless.py` with no renderer at all; the avatar
   controller still integrates motion in the sandbox, so cognition can be
   tested in CI without Godot.

The 82 MB APK and Pastel RPG are therefore **hosts**, not parts of the brain.
They live under `01_ANDROID_HOST/apk_builds` and `10_RPG`; the only thing they
need from Vera is the seven-condition `AnimationTree` and the bridge script.
That is the boundary that was missing, and it is why the APK felt disconnected:
it was never supposed to contain her, only carry her.

---

## 9. Where the Grok / physics material belongs

The Grok notes about RPG physics and particle interactivity are **limb-level
concerns**: collision layers, rigid bodies, particle emitters triggered by
events. They do not belong in `branches/`. The correct seam is the action
result: when an `ActionResult` reports `TOUCH`/`CONSUME` on an object, the
frame already carries the target label, so a Godot-side `VeraEffects` node can
play the matching particle burst. Physics stays in the engine; meaning stays in
the tree. `10_RPG` is the right home for those notes until they become engine
code.

---

## 10. Definition of done

- [x] one ordered tick, twelve steps, replayable `TickReport`
- [x] five senses with per-modality phase behaviour and failure isolation
- [x] Möbius two-pass verification with duals, conflicts preserved
- [x] codex memory with provenance, contradictions, bounded working memory
- [x] one decision per tick, with the reason recorded
- [x] avatar controller that produces arrival-confirmed movement
- [x] loopback bridge, tested against a real socket
- [x] seven laws, each with a test, including an AST scan for network imports
- [x] 58 tests green, standard library only
- [x] GDScript run inside Godot 4.3 headless with a seven-condition `AnimationTree`
- [ ] the real ArcaneWardrobeRPG character and its animations dropped into that rig
- [ ] real camera/mic/sensor organs behind `SensePort`
- [ ] the old 210-script archive merged as branches (see gap register)
- [ ] APK rebuilt with the bridge node and a subtitle label

The last four are the honest remainder. Everything above them is no longer a
plan; it runs.
