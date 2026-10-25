# Untitled — versioned project archive

This repository stores complete snapshots of the project by release. Each top-level
folder is a self-contained copy of the workspace at that release; nothing is shared
between them, so a regression can be traced to the exact version that introduced it.

| Folder | Release | Date | Contents |
| --- | --- | --- | --- |
| [`v0.4.0/`](v0.4.0/) | StitchReaperOS workspace v0.4.0 | 2026-10-24 | Terminal workspace, Vera Bishop limbs, Drive organisation records, v3 mathematics engine, visual-dictionary pack. |
| [`v5.2.0/`](v5.2.0/) | QAZ Academy v5.2.0 | 2026-10-25 | Everything in v0.4.0 plus the full QAZ Academy (4 tracks, 120 modules, 360 lessons), its mathematics bridge, release notes and explorer site. |

Start with [`v5.2.0/qaz_academy/README.md`](v5.2.0/qaz_academy/README.md) for the current
curriculum and [`v5.2.0/qaz_academy/docs/RELEASE_NOTES_V5_2.md`](v5.2.0/qaz_academy/docs/RELEASE_NOTES_V5_2.md)
for what changed.

Earlier releases are never rewritten: fixes go into a new version folder, and the previous
folder stays exactly as it shipped.
