# Dev8 Stage Plan: Library Release Readiness

**Overall status:** Dev8 complete and closed after user review. The outcome releases were published to TestPyPI.

## Objective

Prepare the reusable library for its stable 1.x line while retaining the existing `multigit_lib` public import namespace and `multigit-lib` distribution name. Keep the CLI's separate `multigit_cli` package and `multigit` command; update the CLI's dependency contract for prerelease integration. Bring packaging, Makefiles, tests, documentation, and release guidance into alignment.

Preserve the established library and CLI responsibilities and observable behavior. This stage is release-readiness and dependency integration, not a library import rename or a redesign of repository operations, CLI behavior, or ownership boundaries.

The design document remains the source of final naming, compatibility, packaging, and release policy: [python-multigit-diseno-final.md](python-multigit-diseno-final.md).

## Final Distribution and Import Names

| Purpose | Distribution / installation name | Python import | User-facing command |
|---|---|---|---|
| Reusable library | `multigit-lib` | `multigit_lib` (for example, `from multigit_lib import Gitrepo`) | None |
| CLI application | `multigit` | `multigit_cli` (internal CLI package) | `multigit` |

Installing both distributions is intentional. The CLI package remains importable as `multigit_cli` when installed, but normal users invoke it with the `multigit` shell command. Keeping `multigit_lib` as the library namespace makes the Python import indicate the library component and preserves the existing public import. There is no `multigit` library import package in the final design.

## Stage 0 Verified Baseline

- At the Stage 0 baseline, the library distribution was `multigit-lib==0.0.2.dev4`; its import package was `multigit_lib`, sourced from [lib/src/multigit_lib/__init__.py](lib/src/multigit_lib/__init__.py).
- At the Stage 0 baseline, the CLI distribution was `multigit==0.12.0.dev7`; its implementation package was `multigit_cli`, and its command was `multigit`.
- At the Stage 0 baseline, [cli/pyproject.toml](cli/pyproject.toml) required `multigit-lib>=0.0.2.dev4,<1`.
- The CLI imports `Gitrepo` from `multigit_lib`, and its missing-dependency diagnostic checks for that import name.
- The repository-root legacy `src/` package is retired. The CLI has already migrated to the independently packaged library.
- The legacy root package is retired and the CLI has migrated to the independently packaged library. No library import rename is required under the current final naming decision.
- The library build configuration, Makefile, Sphinx configuration, API pages, tests, README, agent guidance, and CLI integration already use `multigit_lib`. Preserve those references; some current documentation has stale CLI version information.
- The BME requirements install both components as editable packages from their component directories. No environment-layout change is expected.
- Component CI and required branch-protection checks are not active. The untracked `.github/workflows/components.yaml` is outside this stage and must remain untouched.

## Version Decision and Release Boundary

The user selected the prerelease version strategy and wants the CLI tied to the latest library development, not merely any backwards-compatible older prerelease. Its exact serial and matching dependency lower bound must be recorded before implementation. Do not start version bumps or source/test edits while those values remain open.

**Dev8 selection (2026-DEC-13):** `multigit-lib==1.0.0.dev1`; CLI development version `0.12.0.dev8`; CLI requirement `multigit-lib>=1.0.0.dev1,<2`. The older `0.1.0` initial-version statement in the design is superseded planning text: the verified published baseline is `0.0.2.dev4`, and Dev8 begins the prerelease path toward the stable 1.x API contract. Adopt `multigit-lib>=1.0,<2` only once stable `1.0.0` is available for the relevant install/release gate.

### Library prerelease and CLI dependency transition

The user selected the prerelease strategy. The design's final dependency target is `multigit-lib>=1.0,<2`, while the Stage 0 library baseline was `0.0.2.dev4`. A prerelease such as `1.0.0.dev1` does **not** satisfy `>=1.0,<2`; this was verified using the installed PEP 440 specifier implementation.

Use a selected library version of the form `1.0.0.devN` and set the CLI requirement's lower bound to that exact current library development version, for example `multigit-lib>=1.0.0.dev1,<2`. Do not leave a lower bound that permits an earlier `1.0.0.devM`, even if the library is backwards compatible with it. When the library development version is raised again, update the CLI lower bound in the same change set. Keep the `<2` upper bound for the intended 1.x compatibility line; this is a minimum-version contract, not an exact `==` pin. The final `>=1.0,<2` range can replace the temporary range only when a stable `1.0.0` library is available for the relevant install/release gate. Do not publish a CLI artifact with a dependency range that cannot be satisfied by its intended index.

The design's older `0.1.0` initial-version statement was reconciled in Stage 0 as superseded planning text; the actual published baseline was `0.0.2.dev4`, and the selected Dev8 target is `1.0.0.dev1`. Versions remain independently owned by each distribution. The selected Dev8 CLI development version is `0.12.0.dev8`.

TestPyPI uploads and production publication are separate user-authorized actions, not implied by accepting this plan.

## Scope

1. Retain `multigit_lib` as the final library import namespace; do not move or alias the package.
2. Update the CLI's dependency range for prerelease integration so its lower bound equals the latest library development version; verify that its import and missing-library diagnostic still refer to the `multigit_lib` module. Keep the CLI package and console command names unchanged.
3. Update component version metadata, build inputs, and Makefile outputs/dependencies as needed for the new version and release readiness; do not change the library source path solely to rename the package.
4. Update current library usage and API documentation, CLI integration guidance, root/agent guidance, and version/dependency descriptions. Preserve historical publication records and make only accurate current-status changes.
5. Add focused tests for the retained public import surface, library-only boundaries, CLI integration, and the prerelease dependency contract.
6. Validate offline tests, package builds, Sphinx builds, root recursive targets, and clean disposable installations of both distributions.
7. Promote the completed stage's resulting names, versions, dependency contract, evidence, and residual risks into the current status of the design document. Do not add a deep reference to retired stage-plan files.

## Out of Scope

- Publishing to TestPyPI or production PyPI. Each upload requires separate explicit authorization.
- Adding, enabling, or configuring GitHub workflows; changing the untracked workflow file.
- Renaming the `multigit-lib` distribution, `multigit_cli` package, or `multigit` shell command.
- Changing Git status/update behavior, YAML semantics, recursive traversal, CLI output, or exit codes.
- Broad public API redesign, architecture hardening beyond what is necessary for the namespace change, or physical repository extraction.
- Rewriting historical changelog entries or TestPyPI checklists to make them appear current.

## Stage Lifecycle

1. **Stage 0 — Plan review and baseline:** Select the exact prerelease serial and matching CLI dependency floor, inspect the worktree and active Git changes, and capture focused baseline test/build/doc evidence. Make no implementation changes until the plan is accepted and the user explicitly authorizes the stage.
2. **Stage 1 — Version and regression tests:** Once authorized, bump the library to the selected `1.0.0.devN` and the CLI to `0.12.0.dev8`; set the CLI dependency lower bound to exactly that library version, with the agreed `<2` upper bound. Record both changes. Add focused tests for the existing public import surface, library-only boundaries, CLI integration, and dependency metadata, including rejection of earlier library development versions; confirm any changed behavior fails for the expected reason.
3. **Stage 2 — Version and dependency transition:** Keep the `multigit_lib` package and its source path stable, update the library version/release metadata and CLI dependency range, and make only directly required packaging adjustments. Preserve the existing library API and CLI behavior.
4. **Stage 3 — Collateral alignment:** Update current READMEs, Sphinx API references/configuration, agent instructions, changelogs, and design status as applicable. Keep the component and root Makefiles consistent with their actual inputs, outputs, and quality gates.
5. **Stage 4 — Offline acceptance:** Run focused library and CLI tests, then root `make test`, `make build`, and `make doc`. Inspect the built wheel and sdist contents. In isolated disposable environments, validate the library-only install and the CLI-plus-library install, including dependency consistency, import surface, CLI help/version, and an offline local-fixture workflow.
6. **Stage 5 — Closeout:** Record evidence and any remaining release decision. Present the completed stage for review, then close it by recording the review decision without authorizing publication or a later stage.

## Acceptance Criteria

- `multigit-lib` remains the distribution name and `multigit_lib` remains its public Python import package, with `Gitrepo` and `__version__` exposed as documented.
- No `multigit` library import or compatibility alias is added; the CLI's Python package remains `multigit_cli`.
- `multigit` CLI continues to be provided by the `multigit` distribution through `multigit_cli`; it uses the library through its installed package interface. During development, the CLI lower bound equals the latest library development version and excludes earlier development releases; the upper bound remains `<2`. The stable range is `>=1.0,<2` once stable `1.0.0` is available.
- Installing only `multigit-lib` does not install the CLI command. Installing `multigit` installs a compatible library and retains `--help`, `--version`, `--status`, and `--run` behavior.
- Hatch wheel and sdist contain the intended `multigit_lib` package and no unintended `multigit` library package. Component Makefiles and root recursive targets build/test/document the library successfully.
- Current user, API, and agent documentation consistently describe the import name, distribution name, dependency range, and current versions. Historical records remain historical.
- Library, CLI, and root test/build/doc gates pass offline; clean isolated installs pass `pip check` and the focused runtime acceptance checks.
- No publication, workflow change, unrelated behavior change, stage/commit/push, or user-owned Git operation occurs.

## Validation Notes and Risks

- The CLI's missing-dependency handling continues to check the import name `multigit_lib`; user-facing installation instructions name the distribution `multigit-lib`.
- `lib/Makefile` derives its version from the package `__init__.py`; preserve the source path while changing versions. Verify artifact naming and declared package contents from actual build outputs.
- Sphinx imports the library package to obtain its version and uses `automodule`/`autoclass` directives. The root `make doc` gate is required to catch stale API references and import-path problems.
- Do not use the project `example/` workflow as an offline acceptance fixture: its sample `subrepos` points to an SSH GitHub remote. Use local Git fixtures for installed CLI workflow validation.
- If an unrelated failure appears, record the reproduction and stop for review rather than expanding this namespace stage.

## Stage 0 Baseline (2026-DEC-13)

- The user selected `1.0.0.dev1` for the library prerelease and the matching CLI lower bound is recorded above.
- The component worktree had no tracked changes; the untracked `.github/workflows/components.yaml` was left untouched as required by scope.
- Root `make test` passed: 20 library tests and 26 CLI tests.
- Root `make build` passed, including its test and documentation prerequisites; the library and CLI sdists and wheels were produced successfully.
- Root `make doc` passed for both Sphinx stacks, including link checks. Library docs emitted one warning because the configured `_static` directory does not exist.
- The host Python and existing BME environment could not run the suite because GitPython was unavailable. The passing baseline used a temporary Python 3.13 environment with component development dependencies and a process-only `safe.bareRepository=all` Git setting for the local bare-repository fixtures. The existing environment, Git configuration, repository sources, and build artifacts were not modified.

## Stage 1 Red Phase (2026-DEC-13)

- Added an exact library version assertion and a direct-import check for the documented `Gitrepo` and `__version__` public API. Existing library tests continue to guard CLI-owned config/workflow boundaries; existing CLI acceptance coverage verifies the CLI uses the library's `Gitrepo`.
- Added CLI version and dependency-contract checks. The dependency check uses PEP 440 parsing to require the selected library version as the exact lower bound, retain `<2`, accept `1.0.0.dev1`, and reject the earlier `1.0.0.dev0`. Added `packaging` to the CLI development extra for this test.
- Red run: library smoke tests produced 3 passes and the expected failure (`0.0.2.dev4` instead of `1.0.0.dev1`). CLI contract tests produced 3 passes and 2 expected failures (`0.12.0.dev7` instead of `0.12.0.dev8`, and `0.0.2.dev4` instead of `1.0.0.dev1`).
- The user reviewed and approved the red-phase results before the metadata transition.

## Stage 1 Green Phase (2026-DEC-13)

- Library version source now reports `1.0.0.dev1`; CLI version source now reports `0.12.0.dev8`.
- CLI dependency metadata now requires `multigit-lib>=1.0.0.dev1,<2`.
- The focused tests passed: 4 library smoke tests, 5 CLI contract tests, and 1 CLI-to-library integration test. The CLI `pyproject.toml` also parses as valid TOML.
- No runtime behavior or public import namespace changed. Packaging/build acceptance remains for the later validation stage.

## Stage 2 Packaging Verification (2026-DEC-13)

- The library Hatch configuration still builds `src/multigit_lib` and reads its dynamic version from `src/multigit_lib/__init__.py`; the library Makefile derives artifact names from the same version source.
- The CLI Hatch configuration still reads its dynamic version from `src/multigit_cli/__init__.py`, builds `src/multigit_cli`, exposes the `multigit` entry point, and declares the selected library dependency range.
- Isolated Hatchling builds produced `multigit_lib-1.0.0.dev1` and `multigit-0.12.0.dev8` wheels and sdists. Wheel metadata confirmed the distribution names and versions; wheel contents confirmed the separate import-package boundaries; CLI wheel metadata retained the dependency range and console entry point. Both sdists had the expected names and `PKG-INFO` versions.
- No additional packaging or Makefile changes were necessary. Builds used temporary output directories and did not overwrite the existing component artifacts.

## Stage 3 Collateral Alignment (2026-DEC-13)

- Updated root/component READMEs and agent guidance to distinguish the Dev8 source versions and dependency range from older published TestPyPI versions. Historical changelog and publication records remain intact.
- Updated library and CLI Sphinx status/API guidance, made the CLI Sphinx release dynamic from `multigit_cli.__version__`, and aligned the design's current source/published status and resolved version decisions.
- No Makefile changes were required; existing root and component targets remain consistent with the component package paths and quality gates.
- Both component HTML documentation builds passed using temporary output directories. The library build initially emitted a missing `_static` warning; removing the unused `html_static_path` setting resolved it, and a follow-up library build passed without warnings. The CLI build passed with the local library source on `PYTHONPATH`. Root recursive acceptance and link checks were completed in Stage 4.
- No publication or workflow changes were made. `git diff --check` passed.

## Stage 4 Offline Acceptance (2026-DEC-13)

- Root `make test` passed: 21 library tests and 27 CLI tests. Root `make build` passed, including its test and documentation prerequisites; root `make doc` passed for both component Sphinx stacks and link checks.
- Built wheels and sdists were inspected in a disposable copy. Wheel metadata and contents confirmed `multigit-lib==1.0.0.dev1` contains `multigit_lib`, and `multigit==0.12.0.dev8` contains `multigit_cli`, requires `multigit-lib>=1.0.0.dev1,<2`, and exposes the `multigit` entry point. Sdist `PKG-INFO` versions and component source-package boundaries also matched.
- A clean library-only environment installed from a local wheelhouse with `pip --no-index`; `pip check` passed, `multigit_lib` exposed `Gitrepo` and version `1.0.0.dev1`, and neither `multigit_cli` nor the `multigit` command was installed.
- A clean CLI-plus-library environment also installed from the local wheelhouse with `pip --no-index`; `pip check` passed, imports reported CLI `0.12.0.dev8` and library `1.0.0.dev1`, and `multigit --help` / `--version` passed. Against a local bare Git fixture, `--status` reported the missing clone, `--run` cloned it, and a subsequent `--status` reported `UP TO DATE`.
- Builds, documentation, package installs, and workflow checks used disposable temporary directories; existing repository build outputs were not overwritten. No publication or workflow changes were made.

## Stage 5 Closeout (2026-DEC-13)

- Stages 0–4 and their recorded acceptance checks are complete. The user reviewed the work as acceptable, so Dev8 is **closed**.
- The Dev8 source versions were subsequently published to TestPyPI: `multigit-lib==1.0.0.dev1` and `multigit==0.12.0.dev8`. The closeout itself did not authorize publication; the owner completed the uploads after closeout. Neither distribution was published to production PyPI.
- Component CI/workflow refinement remains deferred until after production split publication and the owner's manual post-release acceptance. No later development stage is started by this closeout.
- This closeout does not authorize publication or a subsequent stage.

