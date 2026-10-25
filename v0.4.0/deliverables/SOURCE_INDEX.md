# VERA BISHOP — living tree · source index (v1.0.0)

Generated from `vera_bishop/`. Each row is a file that exists in the
shipped archive; hashes let a copy be checked against the original.

> **Addendum 2026-10-24 — the Godot body.** Added after this manifest was
> generated, so not listed below: `limbs/godot_project/project.godot`,
> `limbs/godot_project/main.tscn` (avatar, seven animations, seven advance
> conditions, subtitle label, bridge attached), `limbs/godot_project/vera_probe.gd`,
> `limbs/godot_project/.gitignore`, `tools/godot_live_check.py` and
> `tests/test_godot_scene.py`. `limbs/vera_bridge.gd` moved to
> `limbs/godot_project/vera_bridge.gd`. Suite is now 70 tests.
> `tools/make_bundle.py` needs `.tscn`/`.godot` added to `INCLUDE` before a
> regenerated bundle can contain the scene.

| file | lines | sha256 (16) | purpose |
|---|---|---|---|
| `README.md` | 129 | `f8ba83d8273af8bd` |  |
| `TREE.md` | 97 | `7cf7b926ddc4ed46` |  |
| `__init__.py` | 49 | `4b1e719a5a0c5d7e` |  |
| `bark/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `bark/contracts.py` | 215 | `6a87383c7417e715` |  |
| `bark/errors.py` | 44 | `bc11b935a7e39680` |  |
| `bark/ports.py` | 70 | `1a7638e25544300d` |  |
| `branches/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/action/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/action/executive.py` | 222 | `4c7fc9a9396b1850` | one decision per tick |
| `branches/affect/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/affect/personality.py` | 227 | `3bae56f62b215857` | OCEAN/Plutchik/relationship |
| `branches/cognition/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/cognition/appraisal.py` | 85 | `59673e1869da631b` |  |
| `branches/cognition/attention.py` | 58 | `25366630665376d6` |  |
| `branches/cognition/mobius.py` | 272 | `2ecdf17de6747f93` | logic gates + two-pass verification |
| `branches/expression/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/expression/avatar.py` | 148 | `2e4fe36f05ccf2e4` | intent -> movement |
| `branches/expression/voice.py` | 67 | `799b9e90e0bbf7db` |  |
| `branches/learning/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/learning/reinforcement.py` | 57 | `835f440fc4082309` |  |
| `branches/memory/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/memory/codex_bridge.py` | 126 | `2f526b67b16f6fce` | memory port onto veracodex |
| `branches/memory/working.py` | 73 | `eb098201517e1245` |  |
| `branches/perception/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `branches/perception/big_five.py` | 59 | `f2b727e164256b09` | fusion |
| `branches/perception/hearing.py` | 67 | `dc464780a2e5830a` |  |
| `branches/perception/organ.py` | 137 | `05ac0131d58b5222` | four-phase sense pipeline |
| `branches/perception/scent.py` | 63 | `4c9a7d0aa086ddfb` |  |
| `branches/perception/sight.py` | 67 | `4162fe557015ec7b` |  |
| `branches/perception/taste.py` | 55 | `1f7ad6efedda12fa` |  |
| `branches/perception/touch.py` | 88 | `a5d0b7f23728412e` |  |
| `leaves/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `leaves/headless.py` | 60 | `717bbcd0319fac81` |  |
| `leaves/terminal_demo.py` | 37 | `eb3be4bf234ef398` |  |
| `limbs/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `limbs/android.py` | 76 | `296c6c2bb4979d11` |  |
| `limbs/godot_bridge.py` | 177 | `50fc2e82e06b0d2e` | TCP bridge |
| `limbs/godot_server.py` | 77 | `1d5d33634d888105` |  |
| `limbs/terminal.py` | 58 | `524673a2dd37b33e` |  |
| `limbs/vera_bridge.gd` | 183 | `10851bd7331da2fd` | Godot receiver |
| `root/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `root/identity.py` | 47 | `ceea53fd075db7af` |  |
| `root/laws.py` | 59 | `9ed811af11ee9def` | laws |
| `root/manifest.py` | 78 | `9160ba9fea59c2eb` | tree verifier |
| `sandbox/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `sandbox/world.py` | 345 | `c0855f2fef128e1f` | world + map + life grid |
| `tests/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `tests/test_avatar.py` | 96 | `e47d3a18273651fa` |  |
| `tests/test_godot_bridge.py` | 99 | `9d5859bd0bc271ed` |  |
| `tests/test_laws.py` | 74 | `cdd3cae579286696` |  |
| `tests/test_loop.py` | 135 | `8d7bcf561d9b91da` |  |
| `tests/test_mobius.py` | 117 | `b255011a58eaa7b6` |  |
| `tests/test_senses.py` | 133 | `09fc5605aad3504b` |  |
| `trunk/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `trunk/bus.py` | 53 | `cf73b50aef0703fe` |  |
| `trunk/kernel.py` | 128 | `377348fdd481f9b9` |  |
| `trunk/loop.py` | 250 | `979db9bb77c29489` | the tick |
| `vendor/__init__.py` | 1 | `e3b0c44298fc1c14` |  |
| `vendor/veracodex/__init__.py` | 19 | `abb29196bfe2decd` |  |
| `vendor/veracodex/__main__.py` | 5 | `307299fda7b77d22` |  |
| `vendor/veracodex/cli.py` | 265 | `059581f0cec5a452` |  |
| `vendor/veracodex/database.py` | 227 | `4d70c06249e42f21` |  |
| `vendor/veracodex/domain.py` | 121 | `a11b87005271a0cc` |  |
| `vendor/veracodex/errors.py` | 36 | `386a845b8d1b182e` |  |
| `vendor/veracodex/ingestion.py` | 214 | `ce8f6c62c2984176` |  |
| `vendor/veracodex/mana.py` | 101 | `44cf4329d4573d0e` |  |
| `vendor/veracodex/mobius.py` | 154 | `6c76fe4616c3975d` |  |
| `vendor/veracodex/retrieval.py` | 78 | `ec41ee22ef4a0b82` |  |
| `vendor/veracodex/service.py` | 503 | `97a69d22567882e1` |  |
| `vendor/veracodex/spellbook.py` | 244 | `aceb5cbd6b329a7f` |  |
| `vendor/veracodex/text.py` | 30 | `46248cab45ff7025` |  |
| `vendor/veracodex/wards.py` | 39 | `d94c4847bd667788` |  |

**74 files, 6809 lines.**

Run with `python -m vera_bishop.leaves.headless --ticks 60`.
Tests: `python -m unittest discover -s vera_bishop/tests -t .` (58 tests).
