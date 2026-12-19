# Final Design Snapshot: python-multigit Split

## Working Repository

- GitHub repository to modify: https://github.com/jmnavarrol/python-multigit

## Final Objective

Retire the legacy root Python distribution only after compatibility, ownership, and zero-reference gates pass. Keep the repository root as a control plane for the independently packaged Hatchling distributions: the reusable library in `lib/` and the CLI in `cli/`. Preserve boundaries that allow later extraction into separate CLI, library, and lifecycle/orchestration repositories.

## Development Status

Dev5 implementation, acceptance, TestPyPI publication, post-publication quality acceptance, and closeout are complete. Dev6 root-package retirement and component ownership transfer are complete: repository-root `src/` and root distribution metadata are absent, while the root Makefile orchestrates `cli/` and `lib/`. Dev7 recursive-discovery acceptance and Dev8 library-release readiness are complete. Dev8's test, build, documentation, package-boundary, and disposable-install gates passed, and both Dev8 distributions were subsequently published to TestPyPI.

The latest TestPyPI releases are `multigit-lib==1.0.0.dev3` and `multigit==0.12.0.dev10`. The published CLI release requires `multigit-lib>=1.0.0.dev3,<2`; the library and CLI package pages are available on TestPyPI at [multigit-lib 1.0.0.dev3](https://test.pypi.org/project/multigit-lib/1.0.0.dev3/) and [multigit 0.12.0.dev10](https://test.pypi.org/project/multigit/0.12.0.dev10/). Historical published releases include `multigit-lib==1.0.0.dev2`, `multigit==0.12.0.dev9`, `multigit-lib==0.0.2.dev4`, `multigit-lib==1.0.0.dev1`, `multigit==0.12.0.dev7`, and `multigit==0.12.0.dev8`; disposable install checks verify library-only and CLI-plus-library behavior. Neither split distribution has been published to production PyPI; production release remains blocked until the full design scope and split-completion requirements are approved.

Dev9 implementation and acceptance are complete and closed after positive owner review. The source pair is `multigit-lib==1.0.0.dev2` and `multigit==0.12.0.dev9`, with CLI dependency `multigit-lib>=1.0.0.dev2,<2`. Both Dev9 artifacts were subsequently published to TestPyPI. No production PyPI or workflow change occurred.

The Python library import remains `multigit_lib` as the final public namespace; no import rename is planned. Dev10 publishes `multigit-lib==1.0.0.dev3` and `multigit==0.12.0.dev10`, with CLI dependency `multigit-lib>=1.0.0.dev3,<2`. Public documentation is coalesced around this pair; manual in-the-wild validation remains a separate owner action. Production PyPI and workflow/CI activation remain separate future decisions.

Split the current single Python distribution into two independent distributions, kept in a single Git repository and still built with hatchling:

1. A reusable library distribution.
2. A command-line distribution.

Both distributions must evolve and be versioned independently.

This split is designed to be implemented in a single repository now while preserving low-coupling boundaries for a possible future extraction into three repositories: command-line, library, and lifecycle/orchestration.

Important rollout constraint:

1. The first released `multigit-lib` version is a compatibility-focused drop-in for current behavior and contracts.
2. Full alignment with the final cmd/lib architecture goals is deferred until the split and migration process is fully completed.
3. During split-parity stages, implementation prioritizes easiest safe split progression and behavior preservation over early architectural purity refactors.

## Final Naming Decisions

### Distribution names (PyPI level)

1. multigit-lib: library distribution.
2. multigit: command-line distribution.

### Import package names (Python level)

1. multigit_lib: import package for the library.
2. multigit_cli: internal import package for the CLI application.

### Shell command name

1. multigit: command exposed by the CLI distribution.

### Library import naming

The library's final public import namespace is `multigit_lib`; the distribution remains `multigit-lib`. The underscore form is a valid Python identifier and makes the library's role explicit. The CLI keeps its separate internal import package `multigit_cli` and exposes the `multigit` shell command. No import rename or compatibility alias is planned.

## Architecture Boundaries

### Library responsibilities (multigit-lib)

1. Receive already-processed native Python data structures.
2. Validate domain-level input coherence.
3. Execute repository status/update logic.
4. Return structured results and raise domain exceptions.

### Library non-responsibilities

1. No direct reading of config files.
2. No environment variable lookup.
3. No console rendering.
4. No sys.exit process termination behavior.

### CLI responsibilities (multigit)

1. Parse command-line arguments.
2. Resolve config sources (file, env vars, flags, future providers).
3. Parse YAML and map it to library input structures.
4. Call library services.
5. Render output and decide exit codes.

### Transitional execution mode (current split stages)

Until split completion is declared, the execution policy is intentionally compatibility-first:

1. Prefer copy-as-is of legacy implementation into `lib/` with minimal behavior changes.
2. Preserve current printing/status/exception behaviors unless a change is strictly required to make packaging, tests, or docs pass.
3. Defer architecture-purity refactors (strict rendering separation, exception-model redesign, boundary cleanup) to post-split hardening phases.
4. The legacy root distribution remained buildable and publishable until its Dev6 retirement; subsequent fixes and releases are component-owned. Future root upload orchestration coordinates component uploads but does not own package metadata or runtime code.

## Data Flow Contract

1. Input adapters live in CLI (for example YAML loader).
2. CLI transforms input into native domain objects accepted by library.
3. Library processes and returns structured result objects.
4. CLI formats those results for end users.

## Pre-Implementation Constraints Gate

All implementation decisions for this split must satisfy the following constraints before code changes are considered valid:

1. Build backend continuity: hatchling remains the build backend for both distributions.
2. CLI compatibility: `multigit --run`, `multigit --status`, `-V`, and `-h` behavior must be preserved.
3. Subrepos compatibility: current YAML contract and relative path semantics remain backward compatible unless explicitly versioned.
4. Test policy: default test execution remains offline, based on local scaffolding and no external network dependency.
5. Documentation policy: Sphinx documentation remains part of deliverables when public API or behavior changes.
6. Tooling policy: no new test framework is introduced unless strictly required.
7. Transitional compatibility policy: the initial library release prioritizes drop-in compatibility over immediate target-architecture purity.
8. Final-architecture policy: strict enforcement of final cmd/lib boundary goals is applied after split completion.
9. Offline parity policy: no migration phase can advance without passing the documented offline parity gate.
10. Publish gate policy: CLI publication is blocked unless the required `multigit-lib` version is already available in the target index.
11. Test migration policy: legacy tests are explicitly migrated by responsibility (library vs CLI) before legacy deletions.
12. Legacy retirement policy: command/code removals are allowed only after replacement coverage and zero-reference checks pass.
13. CI policy: CI is deferred outside the current deployment sequence. Local quality and disposable-install gates remain the release checks until a later maintenance effort explicitly introduces and activates component CI.
14. Makefile dependency policy: component Makefile targets must declare real source-to-target dependencies with concrete outputs; build/package targets must depend on test and doc quality gates.
15. Copy-first migration policy: during parity stages, code/tests/docs are copied into `lib/` and validated there; legacy sources remain in place until explicit retirement gates are met.
16. Legacy releaseability policy: throughout parity stages, the current root/legacy distribution must remain buildable; production publication remains subject to policy 19, and final-PyPI Makefile targets are disabled during the transition to prevent accidental releases.
17. Split-first pragmatism policy: during parity stages, prefer the direct implementation path that preserves current runtime behavior and avoids unnecessary redesign.
18. Deferred-refactor policy: enforce final architecture boundaries strictly only after split completion; before that, boundary violations inherited from legacy code may be tolerated when needed for low-risk parity.
19. Production-publication policy: do not publish either distribution to production PyPI until the full scope of this design snapshot has been reached and the split-completion gates are satisfied. TestPyPI publication may be used for development and in-the-wild validation.
20. Documentation-coalescence policy: final TestPyPI candidate releases must close with READMEs, component documentation, design status, and changelogs written around the resulting stable split as a whole. Intermediate `.devNN` milestones remain implementation evidence or historical records, not the primary public-facing release narrative.

## Target Repository Layout

Root repository acts as control surface only. It contains shared top-level guidance and recursive orchestration, while component implementation remains isolated inside component directories.

		python-multigit/
			README.md
			AGENTS.md
			Makefile  # recursive orchestration only (test/build/doc/clean)
			.bme_project
			.bme_env
			python-virtualenvs/
			cli/ # CLI distribution: multigit
				README.md
				pyproject.toml
				Makefile
				src/
					multigit_cli/
				tests/
				docs/  # sphinx stack owned by cli
			lib/ # Library distribution: multigit-lib
				README.md
				pyproject.toml
				Makefile
				src/
					multigit_lib/  # library's final public import namespace
				tests/
				docs/  # sphinx stack owned by lib

Ownership rules:

1. Root directory: orchestration and cross-component guidance only.
2. cli/: command UX, adapters, rendering, exit-code decisions.
3. lib/: reusable domain processing and repository operations.
4. Each component keeps independent package metadata, tests, docs, and version stream.

## Packaging Rules

### Library
1. project.name = multigit-lib
2. Build backend: hatchling
3. Version source independent from CLI
4. Package to build: lib/src/multigit_lib

### CLI
1. project.name = multigit
2. Build backend: hatchling
3. Console entry point command: multigit
4. Console entry point target: multigit_cli.__main__:main
5. Dependency on library with compatibility range

## Documentation Topology

Documentation is component-owned and recursively orchestrated:

1. lib/docs provides its own Sphinx stack and Makefile-driven doc targets.
2. cli/docs provides its own Sphinx stack and Makefile-driven doc targets.
3. Root Makefile doc target only calls component Makefile doc targets recursively.
4. Documentation publication strategy is component-local unless explicitly redefined later.

## BME Development Environment Strategy

Bash Magic Enviro remains rooted at repository top level:

1. Keep a single root `.bme_project` and root `.bme_env` as default project context.
2. Use optional subdirectory `.bme_env` files only for local context adjustments.
3. Do not introduce nested `.bme_project` files by default, to avoid unnecessary project-context switching.
4. Keep virtualenv lifecycle aligned with BME `python3-virtualenvs` conventions and root `python-virtualenvs` requirements files.

## Dependency Contract Between Distributions

CLI distribution depends on library distribution using a compatible major range:

1. Latest published TestPyPI releases: `multigit-lib==1.0.0.dev3` and `multigit==0.12.0.dev10`; the CLI depends on `multigit-lib>=1.0.0.dev3,<2`.
2. Historical published TestPyPI baselines: Dev9 used `multigit-lib==1.0.0.dev2` and `multigit==0.12.0.dev9` with `multigit-lib>=1.0.0.dev2,<2`; the `0.12.0.dev7` CLI used `multigit-lib>=0.0.2.dev4,<1`.
3. During prerelease integration, set the CLI's minimum library version to the latest `multigit-lib` development version; update that lower bound in the same change whenever the library dev version increases, even when earlier dev releases remain backwards compatible. Keep the `<2` upper bound for the intended 1.x line.
4. Stable 1.x contract: multigit depends on multigit-lib>=1.0,<2.

This allows independent evolution while protecting runtime compatibility.

## Versioning Policy

### Independent versions

1. multigit-lib version is independent.
2. multigit version is independent.

### Original Proposed Initial Versions (Historical)

The original target below predates the actual split-library releases and is retained as historical design context. The library's actual published TestPyPI baseline is `0.0.2.dev4`; Dev8 targets `1.0.0.dev1`.

1. multigit-lib: 0.1.0
2. multigit: 0.12.0

### Update rules

1. Library internal changes without API break: bump only multigit-lib.
2. CLI behavior/features without library API change: bump only multigit.
3. Library API breaking change: major bump in multigit-lib and update CLI dependency range.

### Coordinated major-bump procedure

1. If multigit-lib requires a major bump, publish the new library major first.
2. Publish a CLI release that updates dependency range to the new major.
3. Do not publish CLI with a range that is not yet available in the target package index.

## Release Order

For each release cycle:

1. Build and validate multigit-lib locally first.
2. Build and validate multigit locally against the selected multigit-lib range.
3. Publish multigit-lib to development PyPI and validate installation/compatibility.
4. Pre-flight gate for CLI publish: verify required multigit-lib version exists in target index.
5. Publish multigit to development PyPI and validate full-stack installation.
6. After final split-completion acceptance, publish stable prerelease or stable candidates to TestPyPI for in-the-wild validation.
7. Obtain explicit owner approval for production promotion.
8. Reactivate production PyPI upload targets only after that approval.
9. Publish multigit-lib to production PyPI.
10. Pre-flight gate for CLI publish: verify the required multigit-lib version exists in production PyPI.
11. Publish multigit to production PyPI.

Clarification:

1. Component Makefiles own their package upload commands.
2. The root Makefile may provide coordinated TestPyPI upload orchestration for the pre-production release cycle.
3. Root TestPyPI orchestration must publish multigit-lib before multigit because the CLI dependency range is installable only after the library artifact exists.
4. Production upload targets remain disabled until the owner explicitly reactivates them for the production-promotion phase.

## Operational Gates

### Offline parity gate (required before first multigit-lib stable release)

1. All migrated library tests pass offline.
2. Behavior parity is validated for subrepos loading, status, and update flows.
3. CLI compatibility checks pass for `--run`, `--status`, `-h`, and `-V` against the compatibility target behavior.

### Test migration rules

1. Tests focused on repository/domain logic migrate to library test ownership.
2. Tests focused on argument parsing, rendering, and exit-code mapping migrate to CLI test ownership.
3. During transition, legacy tests may coexist but must remain offline.

### Legacy retirement gate

1. Equivalent replacement capability exists and is reviewed.
2. Replacement tests pass offline in the owning component.
3. CLI integration with published library is validated for releasability.
4. No references to retired legacy internals remain.

### CI ownership model

1. Dev10 and in-the-wild validation use local test/build/doc and disposable-install gates; CI is not a release precondition.
2. Component CI and workflow activation are deferred to a later maintenance effort after production-promotion decisions and the stable baseline are established.
3. CI is not an assured part of the current deployment sequence; a later stage must explicitly approve it.
4. If activated later, the root smoke lane remains optional and non-blocking.

## Functional Design Requirements Preserved

1. CLI remains responsible for user-facing behavior and output.
2. Library remains reusable by external programs without CLI installation.
3. Future extensions, such as configurable subrepos file naming, are handled in CLI adapters unless they require library API evolution.

## Implementation Sequence (Approved)

This is the approved migration strategy that guided the split work. It is retained as historical design context, not as the current checkpoint tracker. Dedicated stage plans govern active milestones; the latest closeout is recorded below.

1. Incubate a new library track in parallel, without moving current production files from their existing locations.
2. Build the first library package, tests, and docs as a compatibility-focused drop-in until behavior parity is reached against the current implementation, using copy-first and minimal-change principles.
3. Publish a first stable `multigit-lib` release only after offline parity and compatibility checks pass.
4. Keep current CLI releaseability unchanged while the new library matures.
5. Adapt the current CLI in place to consume published `multigit-lib` through explicit adapter boundaries.
6. Validate compatibility for `--run`, `--status`, `-h`, `-V`, and subrepos semantics while releasing CLI versions that depend on `multigit-lib`.
7. After integration stability is proven, extract remaining command-only code from legacy areas into the cmd-focused structure.
8. Retire duplicated legacy internals only when replacement coverage is complete.
9. Perform the final repository layout refactor only after functional migration is complete and releases are stable.
10. Refactor both cmd and library components to fully honor the final design goals once split completion is achieved.
11. Normalize root recursive orchestration, component docs/test ownership, and future extraction seams for cmd/lib/lifecycle.

## Historical Development Milestones (Dev2–Dev9)

The entries below summarize the completed stages across the split effort.

### Completed milestones

1. **Dev2 Stage Complete (0.12.0.dev2)**: Legacy cleanup and boundary hardening (G0–G13) finished; duplicate lib-owned code removed; CLI tests re-scoped to command-line validation only; library-domain assertions in lib/tests.
2. **Dev3 Stage Complete (0.12.0.dev3)**: Colorized output restored to CLI via colorama integration (8 status values mapped: ERROR→RED, success→GREEN, warning→YELLOW); **Regression 1 resolved**.
3. **Dev4 Stage Complete (0.12.0.dev4 / multigit-lib 0.0.2.dev2)**: Real-time per-repository output restored through a synchronous library iterator; repository-level failures yield structured `ERROR` results and processing continues. **Regression 2 resolved**.
4. **Dev5 Complete (`multigit==0.12.0.dev5`)**: Dev5 established the independently packaged `cli/` component, integrated it with `multigit-lib`, preserved CLI compatibility, and completed the offline acceptance and component quality gates. Legacy root-package retirement was prepared for the subsequent Dev6 stage.
5. **Development Releases and Dev5 Closeout Complete**: TestPyPI contains `multigit-lib==0.0.2.dev3` and `multigit==0.12.0.dev5`; the CLI release declares `multigit-lib>=0.0.2.dev3,<1`. Post-publication quality acceptance checks passed and the final Dev5 closeout is complete. Production PyPI publication remains blocked by policy 19, and final-PyPI Makefile targets are disabled during the transition.
6. **Dev6 Complete**: The repository-root Python distribution and `src/` package were retired. The root became orchestration/governance only, with `cli/` owning command behavior and `lib/` owning per-repository Git operations.
7. **Dev7 Complete**: Offline recursive-subrepos discovery and self-update behavior were validated. Existing deep traversal and nested discovery behavior remained compatible, and no runtime behavior change was required.
8. **Dev8 Complete (`multigit-lib==1.0.0.dev1`, `multigit==0.12.0.dev8`)**: The library was prepared for the 1.x line, retaining `multigit_lib` and `Gitrepo` as the public library surface. The CLI dependency contract was aligned to `multigit-lib>=1.0.0.dev1,<2`. Packaging, documentation, root gates, offline disposable installs, and local-fixture CLI workflows passed. Both development distributions were subsequently published to TestPyPI; neither was published to production PyPI.
9. **Dev9 Complete (`multigit-lib==1.0.0.dev2`, `multigit==0.12.0.dev9`)**: Final CLI/library ownership boundaries, legacy closure, test/tooling normalization, documentation alignment, and offline acceptance are complete. The CLI requires `multigit-lib>=1.0.0.dev2,<2`. Both development distributions were published to TestPyPI; no production PyPI release or CI/workflow change occurred.

## Current Refactoring Status (2026-DEC-19)

The repository-root Python distribution and `src/` package are retired. The root is orchestration/governance only: `cli/` owns command behavior, YAML loading, recursive workflows, rendering, and exit codes; `lib/` owns normalized per-repository status/update operations.

Dev9 is complete and closed after positive owner review. Historical Dev9 TestPyPI releases are `multigit-lib==1.0.0.dev2` and `multigit==0.12.0.dev9`, with CLI dependency `multigit-lib>=1.0.0.dev2,<2`. The current Dev10 TestPyPI releases are `multigit-lib==1.0.0.dev3` and `multigit==0.12.0.dev10`. Production PyPI publication and component CI remain deferred until the corresponding approved stages.

Dev10 is complete in its public-release coalescence. Its published TestPyPI pair is `multigit-lib==1.0.0.dev3` and `multigit==0.12.0.dev10`, with CLI dependency `multigit-lib>=1.0.0.dev3,<2`. Its stage plan is `plan-finalTestPyPIReleaseInTheWildValidationDev10Stage.prompt.md`. Manual in-the-wild validation remains a separate owner action.

### Development Stage Strategy

Each development stage is managed with the following lifecycle:

1. **Stage plan file created**: Dedicated working document `plan-multigit{Feature}Dev{N}Stage.prompt.md` (e.g., `plan-multigitColorizedOutputDev3Stage.prompt.md`) defines gates, checkpoint criteria, acceptance rules, and parity definitions.
2. **Execution authority**: The stage plan contains the complete checkpoint-by-checkpoint execution model, not this design document. Checkpoints are numbered (C1–C10, G0–G13, etc.) and tracked with status and evidence.
3. **Red/green development**: Before working code is modified, the related distribution version is bumped. Each behaviour change begins with reviewed tests for the intended future behaviour; those tests must fail for the expected reason, and implementation pauses for human review before the green step.
4. **Build evidence**: Session-temporary artifacts (gate outputs, parity matrices, test logs) captured in `build/evidence/{checkpoint}/` during active work. Ephemeral—deleted by `make clean`.
5. **Completion and promotion**: Stage outcomes recorded in "Current Refactoring Status" section (this document). CHANGELOG updated with feature summary. Source code changes committed to git.
6. **Plan file deletion**: Keep the completed stage plan until its outcome is promoted here and used to prepare the next stage. Delete the prior plan after its successor plan is created; stage plans remain working documents, not long-term artifacts.
7. **Permanent record**: Design doc (this file), CHANGELOG, source code, and git history remain. Build evidence is session-temporary.

## Major Stage Roadmap (Dev10–Production Promotion)

The following stages are the remaining roadmap after Dev9. They are guidance, not active stage plans or authorization to begin work. Each stage requires its own reviewed plan and explicit start approval.

These goals intentionally describe outcomes rather than file-level implementation. During each stage's detailed analysis, assess the goal's impact on runtime/API behavior, packaging and dependency metadata, component and root Makefile targets, user and Sphinx documentation, tests, and CI/release gates. Carry applicable collateral work and its acceptance evidence into that stage plan; record when a category is unaffected. Keep exact files, commands, sequencing, and test evidence in the detailed plan.

1. **Dev10 — Final TestPyPI release and in-the-wild validation**: Prepare and publish final library and CLI versions to TestPyPI, with library publication first and a root `upload-tmp` orchestration target that preserves that order. Intermediate `.devNN` stages are implementation history, not the final public-facing release narrative. Before closeout, coalesce the READMEs, component documentation, design status, and changelogs around the overall split result and stable/final candidate versions rather than every intermediate development stage. Validate clean installation and the documented CLI/library contracts outside the development workspace, including real-world local usage. This stage does not enable or activate production PyPI publication.
2. **Future production-promotion effort**: Revisit the full release plan from the stable TestPyPI baseline only after explicit owner approval of the in-the-wild results. Reactivate production upload targets, publish the stable library first and the compatible CLI second, validate production installs, and record the owner's manual post-publication acceptance. This effort is separate from Dev10 and requires a new reviewed plan.

CI and workflow hardening is deferred to a later release/maintenance effort that may begin after production promotion. It will be planned again from the resulting stable baseline and is not an assured part of the current deployment sequence.

Physical extraction into three repositories is deliberately not part of this sequence; defer it until installed integration, component CI, and release workflows are stable, and plan it separately.

## Future 3-Repository Extraction Invariants

The library and CLI are already separate, independently packaged components in this repository. A future extraction into command-line, library, and lifecycle/orchestration repositories must preserve these established boundaries:

1. Keep the existing `cli/` and `lib/` package boundaries stable; repository extraction must not require unrelated runtime redesign or premature relocation within this repository.
2. The CLI consumes the library through its installed distribution and declared compatible version range, not through repository-relative source imports. Releases must preserve the library-before-CLI dependency availability gate.
3. Defer physical extraction into separate repositories until installed integration, component CI, and release workflows are stable; extraction must preserve the validated runtime behaviour.
4. `cli` depends on `lib` only through explicit public interfaces and declared version ranges.
5. Root orchestration and lifecycle governance do not own component business logic.
6. Component docs, tests, and packaging metadata remain self-contained and independently usable.
7. Cross-component assumptions are documented as contracts, not implicit imports.
8. Lifecycle concerns (stack-wide automation and governance) remain separable from `cli`/`lib` runtime behaviour.

## Definition of Done for the Split

1. Installing multigit-lib does not install or expose the multigit shell command.
2. Installing multigit exposes the multigit shell command and pulls a compatible multigit-lib.
3. Library can be imported and used directly from external Python programs.
4. New library track is developed and validated in parallel without early relocation of current production files.
5. A first stable `multigit-lib` release is published after offline parity and compatibility checks.
6. CLI migration happens in place and preserves compatibility for `--run`, `--status`, `-h`, `-V`, and subrepos semantics.
7. CLI releases depending on `multigit-lib` are validated as releasable before legacy command-code extraction begins.
8. Legacy command-only internals are retired only after the legacy retirement gate is fully satisfied.
9. Final repository layout refactor is executed only after functional migration stability is proven.
10. During transition, the initial `multigit-lib` release behaves as a compatibility drop-in and may temporarily defer strict final-boundary purity.
11. After split completion, cmd and library refactors are finalized to fully satisfy the target architecture boundaries and responsibilities.
12. Root `make test`, `make build`, and `make doc` remain functional as recursive orchestration over component Makefiles.
13. Component test suites run offline by default.
14. Component Sphinx stacks build successfully through component targets and root recursive doc target.
15. Publishing remains component-owned and owner-operated. The root may coordinate component `upload-tmp` targets, publish the library before the CLI, and must keep production upload targets disabled until separate reactivation approval. The AI must not execute remote publication operations.
16. Repository keeps low-coupling boundaries that allow future extraction into cmd/lib/lifecycle repositories.

## Resolved Pre-Implementation Decisions

1. **Resolved for Dev8:** select library `1.0.0.dev1` and CLI `0.12.0.dev8`, set the CLI floor to `multigit-lib>=1.0.0.dev1,<2`, and use stable `>=1.0,<2` only when `1.0.0` is available in the target index. The old `0.1.0` initial-version statement is superseded by the actual `0.0.2.dev4` published baseline. The final library import namespace remains `multigit_lib`; no rename or alias is planned.
2. **Resolved for Dev5:** create the design-prescribed `cli/` component now; do not introduce a temporary root `src/multigit_cli` layout.
3. **Resolved for Dev9:** use library `1.0.0.dev2`, CLI `0.12.0.dev9`, and CLI dependency `multigit-lib>=1.0.0.dev2,<2`. Bind the CLI to the latest library development version rather than retaining the older published floor. CI/workflows and production publication remain out of scope.
4. **Resolved for Dev10:** use source candidates `1.0.0.dev3` and `0.12.0.dev10`, with CLI dependency `multigit-lib>=1.0.0.dev3,<2`. Coalesce public documentation, then hand owner-operated library-first TestPyPI publication back to the owner. Stop at manual in-the-wild validation. No AI remote publication, production upload, or CI/workflow activation is authorized.
