# Dev11 Stage Plan: Stable Production Promotion and Live Publication

**Overall status:** Plan draft; Dev11 implementation not started.

## Objective

Promote the validated split baseline into stable, live PyPI distributions,
align all source metadata and public documentation to the stable pair, reactivate
production publication targets only after explicit approval, publish the library
before the CLI, and stop at an owner post-publication validation checkpoint.

Dev11 is the first production-release effort for the split. It does not activate
CI/workflows, extract components into separate repositories, or authorize Git,
tag, branch, push, or remote publication operations by the AI agent.

The design document remains the source of truth:
[python-multigit-diseno-final.md](python-multigit-diseno-final.md).

The completed Dev10 outcome is historical context: the validated final
TestPyPI pair was `multigit-lib==1.0.0.dev3` and
`multigit==0.12.0.dev10`.

## Proposed Stable Release Decision

The likely stable pair is:

- Library: `multigit-lib==1.0.0`
- CLI: `multigit==0.12.0`
- CLI dependency: `multigit-lib>=1.0.0,<2`

This pair may be changed only by explicit owner approval. Stable `1.0.0` must
be available on the target production index before the CLI can be published.

The approved pair must satisfy:

- immutable final version identifiers;
- exact CLI dependency metadata for the stable library major;
- library-first publication;
- unchanged public imports, command, CLI behavior, and subrepos semantics;
- no TestPyPI or historical `.devNN` version presented as the live public baseline.

No stable version or metadata change is authorized by this plan alone.

## Public Documentation Publication-Status Rule

Once the stable pair is explicitly approved, public-facing and code-adjacent
documentation must treat it as already successfully published on production
PyPI, even if the actual upload has not yet occurred.

This applies to READMEs, component READMEs, Sphinx pages, package metadata,
dependency declarations, changelogs, design/public status, examples, package
links, and other public-facing or code-adjacent documentation.

Those surfaces must not describe the stable versions as "next", "pending",
"about to be published", or "not yet published". Only AI agent-development
tracking documents may represent publication as pending until the upload is
complete.

The rule exists to keep public documentation synchronized with the immutable
packages rather than allowing it to remain one release behind after publication.
TestPyPI or `.devNN` release information must not appear on public-facing or
code-adjacent documentation in any way or manner. Only AI agent-development
tracking documents may mention TestPyPI releases or `.devNN` versions.

## Scope

1. Review the Dev10 baseline and explicitly select the stable library/CLI pair.
2. Update library and CLI source metadata, dependency metadata, and directly
   affected tests.
3. Apply only release-critical source/compatibility fixes required for stable
   publication.
4. Coalesce public documentation, design status, changelogs, READMEs, Sphinx
   pages, examples, and package links around the stable live pair.
5. Normalize component tests, Makefiles, build inputs, and production upload
   preparation without activating production targets.
6. Run complete offline, build, documentation, package, and disposable-install
   acceptance against the stable pair.
7. Reactivate the generic production `upload` targets and add root production
   upload orchestration:
   - add `upload`;
   - publish `lib/` first;
   - publish `cli/` only after the library upload succeeds;
   - keep TestPyPI targets available;
   - preserve owner-only publication policy.
8. The owner publishes `multigit-lib` first and then `multigit`, reporting
   package URLs and evidence.
9. The owner validates clean production installs and real-world CLI behavior.
10. Review residual risks and close Dev11 only after explicit owner approval.
9. The owner prepares and executes library-first PyPI publication: publish
   `multigit-lib`, confirm availability, then publish `multigit`.
10. Accept owner publication evidence and post-publication validation results.

## Out of Scope

- CI/workflows and branch-protection activation.
- GitHub Actions, workflow changes, or workflow-based publication.
- Physical extraction of components into separate repositories.
- New CLI options or `subrepos` format features.
- Changes to `--run`, `--status`, `-h`, `-V`, output, relative-path semantics,
  recursive traversal, or exit codes.
- AI-operated PyPI/TestPyPI/Git or other remote write operations.
- User-owned commits, pushes, tags, branches, and releases.
- A second stable publication attempt unless owner-approved.

## Final Architecture and Behavior Contract

- `multigit-lib` remains the library distribution and `multigit_lib` remains
  the public import namespace.
- `Gitrepo` and `__version__` remain available from `multigit_lib`.
- `multigit` remains the CLI distribution and `multigit` remains the console
  command.
- `multigit_cli` remains the CLI implementation package.
- The CLI consumes `Gitrepo` through the installed library interface.
- Library-only installation exposes no `multigit` command.
- CLI-plus-library installation retains `--help`, `--version`, `--status`,
  `--run`, and subrepos behavior.

## Stage Lifecycle

1. **Stage 0 - Stable baseline and version decision**
   - Review the worktree, Dev10 publication outcomes, and the approved design.
   - Confirm a single stable library/CLI version pair.
   - Promote or replace the Dev10 plan as the completed successor plan requires.
   - Stop until the stable pair is explicitly approved.

2. **Stage 1 - Red-phase stable release tests**
   - Add or revise focused tests for stable versions and stable dependency metadata.
   - Add release-readiness assertions for production upload targets.
   - Confirm failures identify only the intended stable-promotion issue.
   - Stop for review before implementation.

3. **Stage 2 - Stable version and metadata transition**
   - Update library and CLI source versions.
   - Set the CLI stable dependency range to the approved library version.
   - Update directly affected tests and metadata.
   - Immediately update public-facing and code-adjacent documentation,
     changelogs, READMEs, Sphinx pages, package links, and examples to present
     the approved stable versions as published.
   - Do not use pending, next, or not-yet-published language on public surfaces;
     only AI agent-development tracking may distinguish source state from live
     production index state.
   - Stop for review before architecture cleanup.

4. **Stage 3 - Final source and compatibility cleanup**
   - Apply only release-critical source corrections.
   - Preserve public API, CLI behavior, subrepos semantics, and package boundaries.
   - Remove remaining legacy or transitional references only after replacement
     coverage and zero-reference evidence pass.

5. **Stage 4 - Stable documentation and release coalescence**
   - Update READMEs and Sphinx pages to the stable live pair.
   - Coalesce changelogs and design status around the stable split.
   - Preserve public surfaces as already describing the stable pair as published;
     do not revert or qualify them as pending.
   - Abstract away DevNN implementation-stage detail from public documentation,
     changelogs, READMEs, and Sphinx pages.
   - Coalesce the public narrative around the stable live split and its
     historical context, not intermediate development stages or TestPyPI milestones.
   - Clearly mark production PyPI and deferred post-production CI/workflow work.
   - Stop before stable acceptance and production target activation.

6. **Stage 5 - Test and Makefile normalization**
   - Normalize component test/build/doc targets.
   - Keep production targets disabled until the publication-preparation gate.

7. **Stage 6 - Local stable acceptance**
   - Run root tests, builds, docs, package inspection, and disposable installs.
   - Verify stable wheel/sdist boundaries and package metadata.
   - Verify `--help`, `--version`, `--status`, `--run`, missing-library behavior,
     and subrepos workflows.
   - Confirm public documentation and package metadata describe the stable pair
     consistently.
   - Stop before production target activation.

8. **Stage 7 - Production orchestration and owner publication handoff**
   - Reactivate the generic production component/root `upload` targets after the
     production-promotion gate.
   - Add root `upload` orchestration:
     - `upload-lib`;
     - `upload-cli: upload-lib`;
     - `upload: upload-cli`;
   - Pre-flight exact library availability and dependency resolution on PyPI
     before CLI upload.
   - Retain TestPyPI targets for development/recovery use.
   - The owner publishes `multigit-lib` first and confirms availability.
   - The owner verifies exact library resolution on production PyPI.
   - The owner publishes `multigit`, then reports package URLs and evidence.
   - The AI performs no production PyPI, TestPyPI, Git, or remote write operation.
   - Stage 7 is complete only after both live distributions have been published;
     owner-only CLI publication must not be omitted or deferred.

9. **Stage 8 - Owner post-publication validation and closeout**
   - Review owner-reported production package URLs and clean installs.
   - Review manual real-world behavior and package coexistence.
   - Record residual risks and approved closeout status.
   - Stop; no automated tool substitutes for owner post-publication acceptance.

## Root Production Upload Target

The explicit production orchestration contract is:

```make
upload: upload-cli

upload-lib:
	$(MAKE) -C lib upload

upload-cli: upload-lib
	$(MAKE) -C cli upload
```

`upload-cli` must depend on successful `upload-lib`, so normal and parallel Make
execution cannot publish the CLI before the library. The CLI-side pre-flight
must verify that the exact stable library version exists and is resolvable from
the production package index before Twine is invoked.

The generic production targets remain disabled or commented until owner approval
of the production-promotion stage. Once activated, they are not restricted to
one preselected version pair. Component upload targets remain owner-operated.

Dev11 may evaluate an optional guard that prevents or warns against publishing
prerelease `.devNN`, `a`, `b`, or `rc` versions to production PyPI. That guard
is a tooling choice, not a requirement that the generic `upload` target remain
permanently version-specific.

## Production Publication Loop

The owner-controlled loop is:

1. Publish `multigit-lib`.
2. Wait until the stable library artifact is index-visible.
3. Verify clean stable library-only installation.
4. Verify CLI metadata accepts the stable library version.
5. Publish `multigit`.
6. Verify clean stable CLI-plus-library installation.

No CLI artifact may be published while the required stable library version is
absent or unresolvable on the target index.

## Acceptance Criteria

- Stable source versions are consistent across `__init__.py`, `pyproject.toml`,
  package metadata, READMEs, Sphinx pages, and changelogs.
- The CLI stable dependency range is `multigit-lib>=1.0.0,<2` for the proposed
  stable pair unless the owner approves a different pair.
- `Gitrepo` and `__version__` remain available from `multigit_lib`.
- `multigit_cli` remains the internal CLI package.
- `multigit` remains the console command.
- CLI behavior and subrepos semantics remain unchanged.
- Library-only installation exposes no `multigit` command.
- CLI-plus-library installation retains `--help`, `--version`, `--status`,
  `--run`, and missing-library handling.
- Root `make test`, `make build`, and `make doc` pass.
- Library and CLI Sphinx HTML/link-check gates pass.
- Wheel and sdist contents remain correctly separated.
- `pip check` passes in clean disposable environments.
- Production PyPI package URLs and installed package metadata are recorded.
- Public documentation describes the stable live split rather than `.devNN`
  implementation milestones.
- No CI/workflow change, Git operation, TestPyPI publication, or AI remote
  publication occurs.

## Manual Post-Publication Validation Gate

The owner installs and runs the published production artifacts on their own
machines or environments and verifies:

- package installation and upgrade behavior;
- command availability;
- `--help`, `--version`, `--status`, and `--run`;
- local Git and subrepos workflows;
- recursive discovery and update behavior;
- package coexistence and dependency resolution.

If validation fails:

- no further production publication occurs;
- the fix remains in Dev11 only when release-critical;
- increment the stable/repair versions and repeat acceptance and publication;
- record the new evidence.

If validation passes:

- the owner explicitly closes Dev11;
- Dev11 completion does not authorize CI/workflow activation or repository extraction;
- future CI/workflow work and three-repository extraction require separate plans.

## Residual Risks

- Stable production artifacts are immutable.
- Production index availability or dependency resolution may lag after upload.
- The exact stable versions and CLI range require explicit owner approval.
- Host-specific Git configuration or credentials may affect manual validation.
- Existing TestPyPI history must remain historical context, not the live narrative.
- CI/workflows and repository extraction remain deferred.
- Production promotion may expose packaging or dependency issues not visible in
  local or TestPyPI environments.
