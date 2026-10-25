# Arcane Wardrobe RPG — Android character-creator prototype

Arcane Wardrobe RPG is a Kotlin / Jetpack Compose Android project focused on building a modular fantasy character creator now, while keeping a clean path toward a touch-controlled RPG. Its visual direction comes from the pastel-neon hooded sorceress and the related character references developed in the conversation.

> **Project status:** interactive prototype / source project. It is not yet a complete RPG engine, and a compiled APK is not included. This workspace does not have Android SDK / Gradle tooling available to build and run an APK. An Android CI workflow is included so the project can be built on a connected GitHub Actions runner.

## What is implemented

- **Android UI:** Kotlin and Jetpack Compose, with `LazyColumn` and `LazyRow` for mobile-friendly setting panels and horizontally scrolling options.
- **3D model viewer:** SceneView / Filament loads the included GLB modules. Drag to orbit and pinch to zoom the camera.
- **Modular clothing and appearance:** bodice, jacket, hood, pauldrons, robe/skirt, lining, hair, eyes, skin palette, footwear, chains, thigh accents, crown, staff and orb can be switched through independently exported GLB parts.
- **Generated asset library:** 638 modular GLB files in `app/src/main/assets/modular/`: 2 base modules and 636 selectable variants, approximately 178 MiB uncompressed after skin/morph data is added. These are iterative blockout assets, not artist-finished sculpts.
- **Five coordinated body-profile variants:** Petite slender, Natural slender, Athletic, Average, and Curvy. Each profile has matching base-body and compatible upper/lower clothing modules.
- **Live body morph controls:** shoulder width, waist width, hip width, chest profile, arm length and leg length sliders are wired to six glTF morph targets. The generated shape deltas are procedural and intentionally conservative; not every mesh category is morph-enabled.
- **Weighted-skeleton prototype:** every modular GLB carries a shared humanoid joint palette, inverse bind matrices, and procedural `JOINTS_0` / `WEIGHTS_0` vertex attributes. The full source-character prototype is also exported as `models/rigged_morphable_sorceress.glb`.
- **Animation clips:** Idle, Walk, Run and Cast exist in the rigged assets. The Move screen integrates held joystick input into scene translation, switches Walk/Run according to stick strength, and supports manual clip selection. This is still a prototype locomotion controller, not a full physics character controller.
- **Wardrobe and color variants:** six hair styles, six hair bases, six accent palettes, multiple eye colors, skin tones, bodices, jackets, hoods, pauldron types, robe silhouettes, lining palettes, footwear and six hem treatments. The asset-catalog validator checks that all choices have corresponding files.
- **Touch movement:** a directional pad and draggable virtual joystick translate the preview continuously through a renderer-independent movement controller. Input is frame-time based, diagonal movement is normalized, run/walk speed is distinct, movement is clamped to an arena boundary, and three circular obstacle volumes block movement with axis sliding. A mini-map shows the player and obstacles. This remains a planar test-arena controller, not a full physics character controller.
- **Local profile handling:** save named slots, load/delete them, automatically preserve the last editor draft, and import/export JSON using Android's document picker.
- **Seven look presets:** Hybrid / Neon, Golden Elf, Lilac Dream, Indigo Rain, Celestial Mage, Crimson Raven and Pastel Adventurer.
- **Asset-generation tools:** source model generator plus scripts to split, recolor and create variants from the provided GLB.
- **Asset validation:** scripts verify the manifest, sample geometry, body-profile width ordering, petite bodice shaping, every selectable path, rig/morph schema, normalized skin weights, inverse bind matrices, and numerically tested bind-pose / animation / morph behavior.
- **Automated checks:** `.github/workflows/android.yml` validates Python asset tools, all 638 GLBs, body-profile geometry, and every UI asset-selection path before separately attempting a debug APK build and uploading the workflow artifact.

## Important current limits

The original supplied model was a static mesh assembly. The generated prototype now adds a skeleton, procedural vertex weights, morph targets, and four animation clips, but its source geometry is still built from disconnected primitive/blockout parts rather than a continuous sculpted body.

Specifically:

- The six shape targets are generated from spatial masks. They are genuine glTF position morph targets and are numerically verified against sample regions, but they need artistic tuning and corrective shapes to behave well at extreme slider values.
- The skeleton uses procedural region-based weights rather than manually painted production skin weights. Some clothing/accessories deliberately use conservative weighting to keep the blockout stable; test every outfit in every extreme pose.
- Body-profile suffixes remain broad, pre-generated starting silhouettes. Fine sliders add further live morph weights on compatible modules, not a complete made-to-measure garment fitting system.
- There is no cloth simulation, gravity, terrain height/ground contact, camera follow, navigation mesh, combat, inventory logic, quests or NPC system yet. The current movement collision is limited to a flat X/Z test arena with circular obstacles and rectangular bounds.
- The character is animated through glTF clips. The joystick moves scene position, not through a physics-based character controller, so terrain navigation and collisions are still future work.
- The viewport assembles many small GLB modules; it still needs performance testing on real devices and likely some module/material consolidation.
- Freckles/eyeliner toggles and the continuous neon-intensity slider are stored in profile data but do not yet render independent decals/material-level changes.
- No APK has been successfully compiled in this authoring workspace. The source has been checked with Python validators, but a full Android/Gradle build remains to be run on an environment with Android SDK access.

These limits are intentional and documented so that saved settings or UI controls are not mistaken for a production feature when the underlying character data does not support it yet.

## Open in Android Studio

1. Extract the project ZIP.
2. Open the `ArcaneWardrobeRPG` folder in a recent Android Studio release compatible with Android Gradle Plugin 9.3.1.
3. Use JDK 17, install Android SDK Platform 37 and Platform-Tools through SDK Manager, and accept the SDK licenses.
4. Let Gradle sync, then run the `app` configuration on an emulator/device. A physical device with a capable GPU is recommended for profiling the multiple GLB parts.

The configured versions are AGP 9.3.1, Kotlin 2.4.20, Gradle 9.5.0, `compileSdk = 37`, `minSdk = 26`, `targetSdk = 36`, and SceneView 4.56.0.

### Build the debug APK

In Android Studio, choose **Build → Build Bundle(s) / APK(s) → Build APK(s)**. Expected output:

`app/build/outputs/apk/debug/app-debug.apk`

The CI build runs `testDebugUnitTest` before `assembleDebug`. The checked-in `gradlew` and `gradlew.bat` are lightweight bootstrap scripts because a standard Gradle wrapper JAR was not available in the authoring workspace. On first run, they download the configured Gradle distribution and therefore require network access. If your policies block that download, install Gradle 9.5.0 and run `gradle assembleDebug` from the project root.

### Build via GitHub Actions

Push the project to a GitHub repository and run the **Android debug build** workflow under Actions (or push a commit). If it passes, download the `arcane-wardrobe-debug-apk` artifact from the workflow run. The workflow has been added to the project, but it has **not** been executed from this workspace.

## App navigation

- **Character:** 3D viewport and scrollable Body, Face/Hair, Wardrobe, and Accessories/Augmentation panels.
- **Move test:** viewport, directional pad, draggable virtual joystick, and scene position readout.
- **Looks:** style presets, saved character slots, JSON import/export.

## Project layout

```text
ArcaneWardrobeRPG/
├── .github/workflows/android.yml
├── app/src/main/
│ ├── assets/models/pastel_neon_hooded_sorceress.glb # original supplied model
│ ├── assets/modular/ # 638 generated modules/variants
│ ├── java/com/arcane/wardroberpg/MainActivity.kt # Compose UI, viewer and controls
│ ├── java/com/arcane/wardroberpg/ProfileStore.kt # draft/slot persistence + JSON
│ └── res/values/strings.xml
├── docs/
│ ├── MOVEMENT_CONTROLLER.md
│ ├── DEFORMATION_TEST_REPORT.md
│ ├── IMPLEMENTATION_ROADMAP.md
│ ├── MODULAR_ASSETS.md
│ └── original-model-readme.md
├── tools/
│ ├── create_fantasy_rpg_model.py
│ ├── build_modular_assets.py
│ ├── build_rigged_morph_assets.py
│ ├── validate_modular_assets.py
│ ├── validate_preview_catalog.py
│ ├── validate_rigged_morph_assets.py
│ ├── validate_skin_deformation.py
│ └── requirements-assets.txt
├── app/src/main/java/com/arcane/wardroberpg/WorldMovement.kt # bounded planar controller
├── app/src/test/java/com/arcane/wardroberpg/WorldMovementTest.kt # controller unit tests
├── gradlew / gradlew.bat
├── build.gradle.kts
└── settings.gradle.kts
```

## Rebuild the modular assets

Requires Python plus the packages in `tools/requirements-assets.txt`:

```bash
python -m pip install -r tools/requirements-assets.txt
# Only regenerate source modular geometry if you intentionally want to rebuild it:
python tools/build_modular_assets.py --clean
# Then restore the rig, morph targets and clips on the newly generated assets:
python tools/build_rigged_morph_assets.py
python tools/validate_modular_assets.py --deep
python tools/validate_preview_catalog.py
python tools/validate_rigged_morph_assets.py
python tools/validate_skin_deformation.py
```

Normal app development does not require rebuilding the asset catalogue. `build_modular_assets.py --clean` regenerates the unrigged source modules; follow it with `build_rigged_morph_assets.py` to restore the skeleton, morphs, and clips. `build_rigged_morph_assets.py --force` requires the external original-asset backup folder and is intended for the asset-authoring environment, not a fresh project extraction.

## Latest movement-controller milestone

- [x] Extract renderer-independent movement rules into `WorldMovement.kt`.
- [x] Use elapsed frame time instead of fixed distance-per-frame.
- [x] Normalize inputs whose magnitude exceeds one to prevent diagonal speed exploits.
- [x] Add arena bounds, three circular obstacle volumes, and axis sliding around blocked movement.
- [x] Route both joystick and D-pad movement through the same collision rules.
- [x] Add an in-editor mini-map and visible collision feedback.
- [x] Add JVM unit tests for diagonal normalization, world bounds, obstacle collision/axis sliding, run speed, and idle stability.
- [ ] Add terrain height, capsule-vs-mesh collision, gravity/jump, and camera follow in a renderer/game-engine integration.

## Recommended next milestones

1. **Art-finished character asset:** Replace the primitive/blockout assembly with a continuous retopologized body; manually weight-paint the skeleton; add corrective shape keys and better hands, face, hair, and feet.
2. **Garment conformance:** Fit each clothing set to the same body topology, add matching weights and corrective morphs, and test intersections at all body-slider extremes and in Walk/Run/Cast poses.
3. **RPG controller:** Add ground collision, gravity, camera follow, facing rotation, terrain movement, and robust run/stop/turn transitions. For a fuller RPG, consider Godot 4 for gameplay while keeping Compose for the native creator.
4. **Appearance polish:** Add artist-authored UV maps and textures, stronger material definitions, actual cloth thickness/folds, decals, and live emissive material controls.
5. **Equipment and gameplay:** Inventory/equipment attachment points, world interactions, dialogue/quests, stats, combat feedback and independent save-game data.
6. **Device validation:** Run Android CI, install on multiple devices, profile GLB loading/frame rate, consolidate materials, add LODs, and optimize transparent cloth overdraw.

The current milestone includes six live glTF morph targets, a weighted-skeleton prototype, Idle/Walk/Run/Cast clips, and movement-facing rotation in the preview. The next major milestone is artist-reviewed deformation quality and testing on a real Android build. See `docs/DEFORMATION_TEST_REPORT.md` for the latest numerical checks and their limits.
