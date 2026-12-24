# Planning Status

Master index of tracked planning work in HBPH+.

_Last updated: 2026-12-24_

## Active / current work

| Item | Kind | Status | Pointer |
|------|------|--------|---------|
| Honeybee-PH v2 (shared collections) | Refactor (cross-repo; packet owned by honeybee_ph) | **Complete** — released as 2.0.0 on 2026-12-22 (PR [#14](https://github.com/PH-Tools/honeybee_grasshopper_ph_plus/pull/14)). `Report Thermal Bridge Data` reads the Model's Thermal Bridges and requires Honeybee-PH 2.0. No other component needed a change | [#13](https://github.com/PH-Tools/honeybee_grasshopper_ph_plus/issues/13), honeybee_ph [`planning/archive/unified-model-registry-v2/`](https://github.com/PH-Tools/honeybee_ph/tree/main/planning/archive/unified-model-registry-v2) |
| PHPP reader scripts no longer import `rich` | Refactor (cross-repo; packet owned by PHX) | **Complete** (2026-12-04, PR [#12](https://github.com/PH-Tools/honeybee_grasshopper_ph_plus/pull/12); released in v1.9.1) — PHX 1.60 drops `rich` from its dependencies, and PHX was the only route found for it into the Ladybug Tools Python. The four CPython scripts under `honeybee_ph_plus_rhino/phpp/` use the builtin `print`; the one `[bold green]` message in three of them is plain text. Not run against Excel | [PHX#157](https://github.com/PH-Tools/PHX/issues/157), PHX `planning/archive/optional-dependency-extras.md` §4.1 |
| `Infiltration from ACH` — 50Pa output unit mismatch | Bug fix | **Implemented** — automated verification passed | [`bug-fixes/infiltration-from-ach-units.md`](bug-fixes/infiltration-from-ach-units.md) |

## Archived

| Item | Kind | Summary | Folder |
|------|------|---------|--------|
| Per-edge Psi-Install into Rhino / Grasshopper | Feature | PHN route-3 `installs` now reaches the HB model; base setter gained a keyed-collection input. Merged HBPH+ #10 / honeybee_grasshopper_ph #71, confirmed via METr | [`archive/phn-psi-install-per-edge/`](archive/phn-psi-install-per-edge/) |
| PH-Navigator v1 integration | Feature | Design docs for the v1 PH-Navigator GH components (shared client, get-versions/constructions/apertures, table build/organize) | [`archive/ph-navigator-v1/`](archive/ph-navigator-v1/) |

## Update rule

When an item reaches `Complete`, fold its outcome into the relevant `context/` doc, then move it to `archive/<slug>/` and add a row to `archive/README.md`.
