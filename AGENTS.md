# AGENTS.md - Quick Guide for AI Agents

This file defines how to work on python-multigit safely, usefully, and consistently.

## 1) Project Goal
The CLI manages Git repositories declared in YAML files named `subrepos`; the library provides reusable per-repository Git operations.

Key components:
- CLI entry point, YAML loading, and recursive workflow: `cli/src/multigit_cli/`
- Per-repository Git operations: `lib/src/multigit_lib/gitrepo.py`

## 2) Functional Source of Truth
Before changing behavior, always align with:
- README.md for user experience, subrepos semantics, and usage expectations.
- Root Makefile for recursive test/build/doc/clean orchestration.
- `cli/pyproject.toml` and `lib/pyproject.toml` for component packaging, dependencies, entry points, and build backends.

Explicit build requirement:
- The build backend is hatchling.build (via Hatch). Do not replace or diverge from it unless explicitly required.

## 3) Official Development Commands
From the repository root:

```bash
make test
make build
make doc
make clean
```

Notes:
- `make test` delegates to the offline suites under `lib/tests` and `cli/tests`.
- make test is the default suite and must remain offline.
- make build depends on test.
- `make clean` removes ignored root/component build outputs only.

Local test scaffolding:
- Component suites build temporary local Git remotes to simulate clone/fetch/pull, branches, and repository states without network access.
- Test helpers are owned by `lib/tests` and `cli/tests`.

## 4) Constraints Agents Must Respect
- Owner-owned artifacts: `TODO.md` and `localnotes.txt` are personal files,
  not AI-maintained documentation. Never read, modify, reorder, summarize,
  or add content to them unless the owner explicitly requests that exact file
  or action.
- Do not break CLI behavior (multigit --run, multigit --status, -V, -h).
- Preserve compatibility with the subrepos YAML structure.
- Do not introduce new test frameworks without clear necessity (current framework is unittest).
- Do not change the semantics of relative configuration paths.
- Keep the CLI's `multigit-lib` lower bound equal to the latest library development version and keep `<2`; use `>=1.0,<2` only once stable `1.0.0` is available in the target index.
- Dev9 implementation uses `multigit-lib==1.0.0.dev2`, `multigit==0.12.0.dev9`, and `multigit-lib>=1.0.0.dev2,<2` unless the user explicitly changes that decision.
- Distinguish local source versions from published TestPyPI/PyPI releases in current documentation; never describe a version as published before its upload is explicitly authorized and completed.
- Avoid broad non-functional style-only rewrites.
- Keep Sphinx documentation as part of the deliverable when a change requires it.
- Respect the component documentation structures under `lib/docs` and `cli/docs` and their generation/publication workflow.
- When adding or editing Python comments/docstrings, use Sphinx-compatible syntax (reStructuredText style when applicable).
- Execute work in small, reviewable increments and stop after each increment for user approval before continuing.
- Do not run publication commands (TestPyPI/PyPI uploads) unless the user explicitly asks for that specific step.
- When adding or editing Makefile targets, model real source-to-target dependencies (inputs and concrete outputs), not stamp-only shortcuts.
- Component-level build targets should depend on test and doc targets so packaging happens only after quality gates pass.
- For Dev10, root `upload-tmp` orchestration provides owner-operated library-before-CLI publication. Define `upload-tmp-lib`, `upload-tmp-cli: upload-tmp-lib`, and `upload-tmp: upload-tmp-cli`, and pre-flight TestPyPI availability of the exact library version before CLI upload.
- Dev10 is in Stage 6 documentation/release coalescence. AI agents must not execute upload targets or perform remote writes; publication remains owner-operated.
- Temporary artifacts policy: prefer paths already ignored by Git (for example build/ or subpaths under it) for one-off scripts, logs, and generated evidence.
- If a repository-root temporary directory is needed for tooling compatibility, it must be explicitly gitignored before use.

## 5) Real Risks Seen in the Suite
Component suites include integration-like Git workflows, but default execution is designed to be offline.

Risks to monitor:
- Behavior differences between local Git versions.
- Fragility from leftover state if component `tests/*/scenarios` directories are not cleaned correctly.
- Implicit filesystem/permissions dependencies from the host OS.

When reporting test results, always distinguish:
1. Logical code failures.
2. Local environment failures (filesystem, permissions, or Git tooling).

## 6) Minimum Checklist Before Calling a Change Complete
1. Run make test and record results.
2. Verify CLI flow still works with --help and --version.
3. Confirm the subrepos contract was not unintentionally altered.
4. If build/dependencies changed, validate consistency with pyproject.toml and Makefile.
5. Briefly document functional impact and residual risks.
6. If documentation or public API is affected, update the owning component docs and validate `make doc`.

### Example CLI Acceptance Gate
Before considering a development stage complete and ready for publication, validate the editable development CLI from `example/` using the sample `subrepos` file:

1. Confirm the directory is clean apart from the original `subrepos` file.
2. Run every CLI mode from that clean state: `-h`/`--help`, `-V`/`--version`, `-s`/`--status`, and `-r`/`--run`; run `-r`/`--run` last.
3. After `-r`/`--run`, run every CLI mode again and confirm each still works.
4. Remove all generated example content and restore the directory to its original state, containing only the sample `subrepos` file.

This is a development/release gate, not a Makefile target. Record its result in the active stage plan or completion report.

## 8) What an Agent Delivery Must Include
- Short summary of functional changes.
- Modified files and reason for each change.
- Executed test results.
- Pending risks/limitations.
- Concrete next steps, if applicable.
