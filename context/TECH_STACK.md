---
DATE: 2026-07-15
STATUS: CANONICAL
---

# HBPH+ — Tech Stack

## Runtime

- **IronPython 2.7** (Rhino/Grasshopper) for all deployed code.
- **CPython** for repo tooling only (black, ruff, bump-my-version) — never installed into Rhino.

## Dependencies

Imports resolve against sibling PH-Tools packages installed in the Rhino Python path (not via pip):

- `honeybee_ph` **2.0 or newer**, `honeybee_ph_rhino` (the base `honeybee_grasshopper_ph` package — **required**), `ph_units`. HBPH+ does not support Honeybee-PH 1.x: the current `hbph_installer.ghx` installs both together. (A copy saved before 2.0 asks pip for `honeybee-ph>=1.x`, which leaves an installed 1.x in place, but still takes HBPH+ from `main`.) Only `Report Thermal Bridge Data` needs 2.0 (it reads `model.properties.ph.thermal_bridges`); on 1.x it stops with a message that says to run the latest installer.
- Ladybug/Honeybee core.
- `.NET` APIs (`Rhino`, `Grasshopper`, `System`).

`typings/` holds `.NET`/GH API stubs (`Grasshopper/`, `System/`) for static checking only.

Backend integration libraries in `honeybee_ph_plus_rhino/`: `phpp/` (PHPP readers — climate, room ventilation, variants), `plotly/` (Ladybug data plotting), `sql/` (EnergyPlus SQLite readers).

## Packaging

- Not a pip package — `pyproject.toml` carries tooling + bump-my-version config only. Distribution is the `.ghuser` user objects (regenerated on release).

## Dev loop (fsdeploy)

`.vscode/settings.json` `fsdeploy` (`deployOnSave: true`) copies the package on every save to: the `ladybug_tools/.../site-packages/` path Grasshopper imports at runtime, and the sibling `PHX/.venv/`. Saving a `gh_compo_io/` logic file updates the live Rhino install with no build step. Only the `.ghuser` facade needs a rebuild, and only when the facade changes.

## Testing

- Dependency-stubbed CPython unit tests in `tests/` cover isolated logic.
- These tests do not prove Rhino/Grasshopper compatibility; verify integration changes against sibling backend repos or in Rhino/GH.

## Versioning & release

- **`main` requires CI and allows auto-merge.** The ruleset *main: CI must pass* requires the PR checks, so a PR can arm auto-merge and GitHub merges it once they pass. Repository admins (direct planning pushes) and the deploy key *Release bump (CI)* bypass it. The release job in `.github/workflows/release.yml` pushes with that key (secret `RELEASE_DEPLOY_KEY`), because GitHub Actions' own token cannot bypass a repository ruleset. The key is written to disk only inside the push step; checkout keeps no credentials, so the dependencies, builds and tests in the same job never see it. Version commits carry `[skip ci]` (`message` under `[tool.bumpversion]`), and the job checks the marker before it pushes. An empty secret, a removed or read-only key, or a missing bypass all fail the release at the push step, before anything is published: fix the key or the ruleset, then run the workflow again.
- `bump-my-version` rewrites `RELEASE_VERSION` in `_component_info_.py`, commits (`bump: … [skip ci]`), tags `v{version}`.
- `.github/workflows/release.yml` handles the release (manual dispatch or `repository_dispatch` from the base repo's orchestrator).
- Do not hand-edit versions.

## Docs

- No `docs/` folder / docs-hub spoke in this repo.
