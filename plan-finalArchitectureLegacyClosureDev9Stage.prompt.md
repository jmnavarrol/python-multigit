# Dev9 Stage Plan: Final Architecture and Legacy Closure

**Overall status:** Dev9 complete and closed after positive owner review.

## Objective

Complete the final CLI/library ownership boundaries, retire remaining legacy
or transitional references, and normalize component tests, documentation,
Makefiles, and root orchestration.

Dev9 is architecture-completion and behavior-preservation work. It does not
change the public CLI behavior, subrepos YAML semantics, distribution names,
public library namespace, or production release policy.

The design document remains the source of final naming, compatibility,
packaging, and release policy:
[python-multigit-diseno-final.md](python-multigit-diseno-final.md).

## Final Distribution and Import Names

| Purpose | Distribution / installation name | Python import | User-facing command |
|---|---|---|---|
| Reusable library | `multigit-lib` | `multigit_lib` | None |
| CLI application | `multigit` | `multigit_cli` | `multigit` |

Preserve `Gitrepo` and `__version__` as the documented library public API.
Do not add a `multigit` library import package or compatibility alias.

## Dev8 Baseline

The completed Dev8 effort established:

- `multigit-lib==1.0.0.dev1`
- `multigit==0.12.0.dev8`
- CLI requirement `multigit-lib>=1.0.0.dev1,<2`
- `multigit_lib` remains the library import namespace.
- `multigit_cli` remains the CLI implementation package.
- The root distribution and repository-root `src/` package are retired.
- Root test, build, documentation, package-boundary, and disposable-install
  gates passed.
- Both distributions were published to TestPyPI.

Published package references:

- <https://test.pypi.org/project/multigit-lib/1.0.0.dev1/>
- <https://test.pypi.org/project/multigit/0.12.0.dev8/>

## Version Decision

Dev9 introduces real source changes, so it requires a new development library
and CLI version pair.

**Approved Dev9 source selection:** library `1.0.0.dev2`; CLI `0.12.0.dev9`;
CLI requirement `multigit-lib>=1.0.0.dev2,<2`.

Backward or forward compatibility with `1.0.0.dev1` is not sufficient.
The CLI lower bound must equal the latest library development version and
force a current CLI-to-library pairing.

Retain the `<2` upper bound for the intended 1.x compatibility line. Adopt
stable `>=1.0,<2` only for the stable 1.x publication gate, after stable
`1.0.0` is available on the target index.

## Scope

1. Audit and enforce the final CLI/library ownership boundaries.
2. Confirm CLI-owned argument parsing, YAML loading, recursive orchestration,
   rendering, and exit-code decisions.
3. Confirm library-owned normalized repository status/update operations and
   domain results.
4. Remove or retire transitional implementations and references only after
   replacement coverage and zero-reference checks pass.
5. Reconcile tests so they verify public behavior rather than historical
   implementation details.
6. Normalize component test ownership, Makefiles, root recursive orchestration,
   and source-to-target dependencies where required.
7. Align current READMEs, Sphinx configuration/API pages, agent guidance,
   changelogs, and design status.
8. Run full offline component and root acceptance gates.
9. Promote Dev9 outcomes into the design document and closeout record.

## Final Architecture Boundaries

### CLI responsibilities

- Parse command-line arguments.
- Resolve configuration sources and working paths.
- Load and normalize `subrepos` YAML.
- Run recursive repository orchestration.
- Render repository and error status.
- Map orchestration errors to process exit codes.
- Use `Gitrepo` through the installed `multigit_lib` public interface.

### Library responsibilities

- Accept normalized native repository configuration structures.
- Perform per-repository status and update operations.
- Return structured repository results.
- Raise domain exceptions or return domain-error information according to the
  existing public behavior.

### Library non-responsibilities

- No direct `subrepos` file discovery or YAML parsing.
- No CLI argument or environment adaptation.
- No console rendering.
- No process termination or CLI exit-code decisions.

## In Scope

- Small, observable boundary corrections that preserve existing behavior.
- Test additions or revisions proving CLI/library ownership.
- Removal of reachable references to retired repository-root internals.
- Removal of duplicate or transitional implementation after replacement
  coverage passes.
- Component packaging metadata updates required by the new Dev9 versions.
- Component Makefile or root Makefile normalization required by concrete
  build inputs and outputs.
- Current-facing documentation and release-status updates.
- Historical release records and Dev8 outcomes remain preserved where useful.

## Out of Scope

- TestPyPI or production PyPI publication.
- Stable `1.0.0` metadata or replacement of the prerelease dependency floor.
- GitHub Actions, workflows, or branch-protection checks.
- Physical extraction into separate repositories.
- New CLI options or subrepos-format features.
- Changes to `--run`, `--status`, `-h`, `-V`, output, or exit codes.
- Broad API redesign, exception-model redesign, or performance refactoring
  unrelated to split-completion boundaries.
- Personal backlog items not explicitly included in this plan.

## Stage Lifecycle

1. **Stage 0 - Baseline and boundary audit:** Inspect the worktree and
   current component boundaries. Capture baseline tests, builds, docs,
   package contents, and disposable-install evidence. Make no implementation
   changes until this plan is accepted.
2. **Stage 1 - Red-phase boundary tests:** Add or revise focused tests that
   expose unresolved ownership, legacy, or zero-reference violations. Confirm
   failures identify the intended issue before implementation.
3. **Stage 2 - Version transition:** Bump the library to `1.0.0.dev2`, bump
   the CLI to `0.12.0.dev9`, and set the CLI lower bound to
   `multigit-lib>=1.0.0.dev2,<2`.
4. **Stage 3 - Architecture cleanup:** Apply narrowly scoped source changes
   that establish final CLI/library ownership while preserving behavior.
5. **Stage 4 - Test and tooling normalization:** Reconcile component test
   ownership and Makefiles/root orchestration. Remove remaining transitional
   references only after replacement gates pass.
6. **Stage 5 - Collateral alignment:** Update current READMEs, Sphinx pages,
   agent guidance, changelogs, and design status without rewriting historical
   release records.
7. **Stage 6 - Offline acceptance:** Run full tests, builds, docs, package
   inspections, disposable installs, and local-fixture workflows.
8. **Stage 7 - Closeout:** Record evidence and residual risks, set the plan
   to waiting for user review, and stop. A positive review closes Dev9 but
   does not authorize publication or a later stage.

## Acceptance Criteria

- `multigit-lib` remains the distribution name and `multigit_lib` remains the
  public import namespace.
- `Gitrepo` and `__version__` remain available from `multigit_lib`.
- `multigit_cli` remains the internal CLI package and `multigit` remains the
  console command.
- The CLI imports repository operations through `multigit_lib`, not
  repository-relative library source paths.
- The CLI owns YAML parsing, recursive traversal, rendering, and exit codes.
- The library owns per-repository status/update operations and accepts
  normalized repository configuration structures.
- The CLI dependency lower bound equals the latest library development
  version and retains `<2`.
- Earlier library development versions are not enough to satisfy the Dev9 CLI
  dependency contract.
- No reachable references remain to retired repository-root package internals.
- Legacy implementation is removed only where equivalent component-owned tests
  prove replacement coverage.
- Component test suites remain offline and unittest-based.
- Component and root Makefiles build/test/document the actual component
  package paths.
- Sphinx HTML and link-check gates pass for both components.
- Library-only installation does not install or expose the `multigit` command.
- CLI-plus-library installation retains `--help`, `--version`, `--status`,
  and `--run` behavior.
- Wheel and sdist contents remain correctly separated by distribution.
- `pip check` passes in clean disposable environments.
- No publication, workflow change, unrelated behavior change, stage/commit/push,
  or user-owned Git operation occurs.

## Legacy Retirement Gate

Legacy or transitional implementation may be removed only when all applicable
checks pass:

1. A replacement implementation exists in the owning component.
2. Component-owned replacement tests pass offline.
3. CLI/library integration tests preserve observable behavior.
4. Documentation and package metadata describe the replacement boundary.
5. Targeted zero-reference searches find no remaining retired-internal imports,
   modules, or compatibility logic.
6. Full root and component acceptance remain green.

If a removed item cannot be covered by replacement evidence, leave it intact
and record it as an explicit residual risk for later review.

## Validation Notes and Risks

- Dev9 must not normalize behavior by changing status strings, output layout,
  recursive traversal order, relative-path semantics, or exit codes.
- Local Git fixtures remain the default validation mechanism.
- Do not use the `example/` workflow as an isolated install fixture while it
  contains network or SSH remotes.
- The current TestPyPI releases may be used as offline-install context, but
  Dev9 cannot assume that a new library artifact is available in an index
  until a separate publication action explicitly puts it there.
- A source-only environment may not prove package-installed behavior; use
  disposable wheel/sdist installations for final acceptance.
- The untracked `.github/workflows/components.yaml` is outside this stage and
  must remain untouched.
- Component CI and required branch-protection changes remain deferred.
- If an unrelated failure appears, reproduce and record it; do not expand the
  stage to unrelated backlog or runtime work.

## Baseline Evidence

Record baseline evidence before implementation:

- Worktree and staged-file status.
- Library and CLI test counts.
- Root `make test`, `make build`, and `make doc` results.
- Wheel/sdist names and contents.
- Installed package metadata and dependency ranges.
- CLI help/version/status/run behavior.
- Library-only and CLI-plus-library import boundaries.
- Missing-library handling and exit behavior.
- Sphinx HTML/link-check results.
- Any known residual risk or unrelated failure.

## Stage 0 Plan Gate

Stage 0 completed after baseline review. Implementation was approved. Stage 1
red tests, Stage 2 version transition, Stage 3 architecture cleanup, Stage 4
test/tooling normalization, Stage 5 documentation alignment, and Stage 6
offline acceptance completed successfully. Stage 7 recorded the closeout
evidence and residual risks below. The owner reviewed and approved the
current status, closing Dev9. Publication and later stages remain separate.

## Stage 7 Closeout

**Outcome:** Dev9 implementation and acceptance passed; no publication or
workflow change occurred during the stage.

**Completed evidence:**

- Baseline and final offline library suite: 23 tests.
- Baseline and final offline CLI suite: 28 tests.
- Root `make test`, `make build`, and `make doc` gates passed.
- Library and CLI wheel/sdist boundaries passed.
- Library-only disposable install passed `pip check` and exposed no `multigit`
  command.
- CLI-plus-library disposable install passed `pip check`; `--help` and `-V`
  passed.
- Missing `multigit_lib` handling returned the documented clear runtime error.
- Sphinx HTML and link-check gates passed for both components.
- Repository-root `src/` remains retired and the untracked workflow file remains
  untouched.

**Residual risks:**

- Dev9 was published after closeout to TestPyPI:
  [multigit-lib 1.0.0.dev2](https://test.pypi.org/project/multigit-lib/1.0.0.dev2/)
  and [multigit 0.12.0.dev9](https://test.pypi.org/project/multigit/0.12.0.dev9/).
- Stable `1.0.0` and stable CLI dependency metadata remain deferred.
- Component CI and branch-protection activation remain deferred.
- No production PyPI publication was performed.

The positive Dev9 review closes this stage. It does not authorize publication,
workflow changes, or a later stage.
