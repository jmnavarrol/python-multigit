# Dev10 Stage Plan: Final TestPyPI Release and In-the-Wild Validation

**Overall status:** Stage 6 complete. Stage 7 awaiting owner publication.

## Objective

Finalize the library and CLI distributions for TestPyPI, normalize the root
publication workflow around the required library-before-CLI dependency chain,
coalesce public-facing documentation, prepare the owner publication handoff,
and support the owner's manual in-the-wild validation checkpoint.

Dev10 is the pre-production release stage. It does not publish either
distribution to production PyPI, reactivate production upload targets, activate
component CI, or change GitHub workflows.

The design document remains the source of truth:
[python-multigit-diseno-final.md](python-multigit-diseno-final.md).

## Dev9 Baseline

Dev9 is complete and closed.

- Library source: `multigit-lib==1.0.0.dev2`
- CLI source: `multigit==0.12.0.dev9`
- CLI dependency: `multigit-lib>=1.0.0.dev2,<2`
- Both Dev9 distributions have been published to TestPyPI.
- The root distribution and repository-root `src/` package remain retired.
- Library and CLI package boundaries, offline suites, builds, docs, and
  disposable-install behavior passed the approved Dev9 acceptance gates.

Dev10 begins from that baseline and prepares the final TestPyPI release pair.

## Final Release Decision

Dev10 may produce:

- a stable pair for TestPyPI, or
- a final prerelease candidate pair for TestPyPI.

The exact pair must be selected and explicitly approved before source metadata
is changed.

The approved pair must satisfy:

- `multigit-lib` and `multigit` have final, immutable version identifiers.
- The CLI dependency lower bound equals the selected library version.
- The CLI dependency retains `<2` unless the owner explicitly changes the
  intended compatibility line.
- Stable `>=1.0,<2` is used only if stable `1.0.0` is available on the target
  index.
- Each TestPyPI version is unused and available for one-time publication.

No version decision is authorized by this plan alone.

## Scope

1. Select and approve final TestPyPI library and CLI versions.
2. Update component source metadata and CLI dependency metadata consistently.
3. Apply only final ownership or compatibility fixes required for the release.
4. Normalize component tests and Makefiles for final candidate inputs and outputs.
5. Add owner-operated root TestPyPI publication orchestration:
   - add `upload-tmp`;
   - publish `lib/` first;
   - publish `cli/` only after the library upload succeeds;
   - keep production `upload` targets disabled.
6. Run complete offline and disposable-environment acceptance.
7. Coalesce current READMEs, Sphinx pages, design status, and changelogs around
   the final split result rather than every intermediate `.devNN` milestone.
8. Prepare the owner for library-first TestPyPI publication and stop.
9. Accept the owner's publication and validation results for review.
10. Stop at a manual in-the-wild validation checkpoint and await owner feedback.

## In Scope

- Final source-version and package-dependency metadata updates.
- Small release-readiness fixes exposed by final tests or package inspection.
- Component test revisions that prove public behavior.
- Component Makefile normalization required by final build and upload inputs.
- Root `upload-tmp` orchestration that delegates in the required order.
- Owner-operated TestPyPI library and CLI publication tooling.
- Package metadata, wheel/sdist, and clean disposable-install validation.
- README, Sphinx, changelog, design-status, and agent-guidance alignment.
- Residual-risk and closeout recording.

## Out of Scope

- Production PyPI publication.
- Reactivating component or root production `upload` targets.
- CI/workflows and branch-protection activation.
- GitHub Actions changes.
- Physical extraction into separate repositories.
- New CLI options or `subrepos` format features.
- Changes to `--run`, `--status`, `-h`, `-V`, output, relative-path semantics,
  recursive traversal, or exit codes.
- Manual in-the-wild validation performed by the AI agent.
- User-owned Git operations, commits, pushes, tags, and branches.
- AI-operated TestPyPI, Git, or other remote write operations.

## Final Architecture Boundary

### CLI ownership

- Argument parsing and mutually exclusive command modes.
- Configuration source and working-path resolution.
- `subrepos` YAML loading and normalization.
- Recursive repository traversal.
- Repository and error rendering.
- Process exit-code translation.
- Consumption of `Gitrepo` through the installed `multigit_lib` interface.

### Library ownership

- Per-repository status and update operations.
- Acceptance of normalized repository configuration structures.
- Structured repository results.
- Existing public exception/domain behavior.
- Public `Gitrepo` and `__version__` exports.

### Library non-responsibilities

- No `subrepos` file discovery or YAML parsing.
- No CLI argument adaptation.
- No console rendering.
- No process termination or exit-code decisions.

Preserve observable behavior and subrepos semantics throughout Dev10.

## Stage Lifecycle

1. **Stage 0 - Final baseline and version decision - DONE**
   - Review the worktree and the Dev9 baseline.
   - Confirm a single final library/CLI version candidate pair.
   - Capture baseline tests, builds, docs, package metadata, and residual risks.
   - Stop until the version pair is explicitly approved.

2. **Stage 1 - Red-phase release readiness tests - DONE**
   - Add or revise focused tests for final versions, dependency metadata,
     public package boundaries, and root upload orchestration.
   - Confirm failures identify only the intended release-readiness issue.
   - Stop for review before implementation.

3. **Stage 2 - Final version and metadata transition - DONE**
   - Bump the library and CLI source versions.
   - Set the CLI dependency lower bound to the approved final library version.
   - Retain `<2` unless an explicit stable-policy decision changes it.
   - Update directly affected tests and metadata.

4. **Stage 3 - Final architecture and behavior cleanup - DONE**
   - Apply only release-readiness corrections in the owning component.
   - Preserve CLI behavior and subrepos semantics.
   - Remove remaining legacy or transitional references only after replacement
     coverage and zero-reference evidence pass.

5. **Stage 4 - Test, Makefile, and root orchestration normalization - DONE**
   - Reconcile component test ownership.
   - Normalize component build/doc/upload targets.
   - Add root `upload-tmp` orchestration:
     - define `upload-tmp-lib`;
     - define `upload-tmp-cli: upload-tmp-lib`;
     - define `upload-tmp: upload-tmp-cli`;
     - pre-flight TestPyPI availability of the exact library version in the
       CLI upload path before invoking Twine.
   - Keep production targets commented or disabled.

6. **Stage 5 - Local full acceptance - DONE**
   - Run root tests, builds, docs, package inspections, and disposable installs.
   - Verify library-only and CLI-plus-library boundaries.
   - Verify `--help`, `--version`, `--status`, `--run`, and missing-library behavior.
   - Confirm no unrelated workflow or source change is present.
   - Stop before publication for explicit approval.

7. **Stage 6 - Documentation and release coalescence - DONE**
   - Update current READMEs and Sphinx pages to the final TestPyPI pair.
   - Coalesce changelogs around the overall split result and public behavior.
   - Preserve useful historical milestones only where they add context.
   - Remove stale unpublished, proposed, intermediate, or contradictory status.
   - Clearly mark TestPyPI-only publication and deferred production promotion.
   - Stop before any owner publication action.

8. **Stage 7 - Owner publication handoff**
   - The owner publishes `multigit-lib` first and confirms it is available.
   - The owner verifies the exact library version and dependency resolution.
   - The owner publishes `multigit`, then reports package URLs and evidence.
   - The AI performs no TestPyPI, Git, or other remote write operation.
   - Return to this session with the publication results.

9. **Stage 8 - Owner validation review and closeout**
   - Review the owner's reported package URLs and installation evidence.
   - Review manual in-the-wild behavior and failures, if any.
   - Record approved closeout status or the next release-critical Dev10 fix.
   - Set the plan to waiting for manual owner validation or closed after review.
   - Stop; no automated tool is considered a substitute for this checkpoint.

## Root Upload Target

The approved root target must make cross-distribution order explicit for the
owner-operated publication handoff:

```make
upload-tmp: upload-tmp-cli

upload-tmp-lib:
	$(MAKE) -C lib upload-tmp

upload-tmp-cli: upload-tmp-lib
	$(MAKE) -C cli upload-tmp
```

`upload-tmp-cli` must depend on successful `upload-tmp-lib`. This dependency
must be represented in Make, not implemented only as a script that happens to
run sequentially, so the ordering remains correct under normal and parallel
Make execution.

The CLI upload target must also pre-flight the target index before invoking
Twine. It must verify that the exact library version selected by the CLI
dependency metadata exists through the same named Twine profile used for upload.
The supported conventional profiles are `testpypi` and `pypi`; profile resolution
and configuration remain entirely Twine's responsibility. The CLI target must
stop if that library artifact is absent or not yet visible.

The library and CLI Make targets may retain component-local names such as
`upload-tmp`; the root names above are the cross-component orchestration contract.
Aliases may improve direct observability, but they must not replace or weaken
the explicit library-before-CLI dependency.

Do not enable production upload targets. The AI must not execute any component
or root upload target or perform any remote write operation.

## Owner TestPyPI Publication Handoff

The owner-controlled loop is:

1. Publish `multigit-lib`.
2. Wait until the artifact is index-visible.
3. Verify clean library-only installation.
4. Verify CLI metadata accepts the published library version.
5. Publish `multigit`.
6. Verify clean CLI-plus-library installation.

Do not publish a CLI artifact while the required library version is absent or
unresolvable on the target index. Twine and credentials remain owner/configuration
concerns. This session must not commit credentials or alter unrelated user
configuration.

## Acceptance Criteria

- Final source versions are consistent across `__init__.py`, `pyproject.toml`,
  package metadata, READMEs, Sphinx pages, and changelogs.
- The CLI lower bound equals the approved final library version.
- The CLI retains `<2` unless the owner explicitly changes that contract.
- `Gitrepo` and `__version__` remain available from `multigit_lib`.
- `multigit_cli` remains the internal CLI package.
- `multigit` remains the console command.
- CLI behavior and subrepos semantics remain unchanged.
- Library-only installation exposes no `multigit` command.
- CLI-plus-library installation retains `--help`, `--version`, `--status`,
  and `--run`.
- Root `make test`, `make build`, and `make doc` pass.
- Library and CLI Sphinx HTML/link-check gates pass.
- Wheel and sdist contents remain correctly separated.
- `pip check` passes in clean disposable environments.
- The owner-operated root `upload-tmp` target uploads the library first and the CLI second.
- TestPyPI package URLs and installed package metadata are recorded.
- Public documentation and changelogs describe the overall final split rather
  than every intermediate development stage.
- No production PyPI upload, workflow change, commit, push, tag, or branch
  operation occurs.

## Manual In-the-Wild Validation Gate

Automated acceptance ends before external validation and before any owner
publication action.

The owner will install and run the published TestPyPI artifacts on their own
machines or environments and manually verify relevant real-world behavior.
This includes, as applicable:

- installation and upgrade behavior;
- CLI command availability;
- `--help`, `--version`, `--status`, and `--run`;
- local Git and subrepos workflows;
- recursive discovery and update behavior;
- package coexistence and dependency resolution.

The owner reports success or failure. Dev10 remains open after this gate.

If validation fails:

- no production publication occurs;
- the fix remains on the Dev10 scope only when it is release-critical;
- increment the final TestPyPI versions and repeat publication/validation;
- record the new evidence and residual risks.

If validation passes:

- the owner explicitly closes Dev10;
- Dev10 completion does not authorize production PyPI publication;
- production promotion and later CI/workflow stages require separate plans and
  explicit approval.

## Residual Risks

- TestPyPI artifacts are immutable; a bad artifact requires a new version.
- TestPyPI availability or dependency resolution may lag immediately after
  upload.
- External/manual validation cannot be reproduced or automated by this session.
- Stable or prerelease naming must be confirmed before immutable publication.
- Production PyPI remains intentionally deferred.
- Component CI and GitHub workflows remain deferred.
- Host-specific Git configuration or external credentials may affect manual
  validation but must not alter source behavior.
