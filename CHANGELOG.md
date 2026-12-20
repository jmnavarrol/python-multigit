# CHANGELOG

## Next Release
* Dev10 final split releases are `multigit-lib==1.0.0.dev3` and `multigit==0.12.0.dev10`, with CLI dependency `multigit-lib>=1.0.0.dev3,<2`.
* Published to TestPyPI: [multigit-lib 1.0.0.dev3](https://test.pypi.org/project/multigit-lib/1.0.0.dev3/) and [multigit 0.12.0.dev10](https://test.pypi.org/project/multigit/0.12.0.dev10/).
* Dev10 manual in-the-wild validation is complete and successful.
* Differences from [previous tag](/../../compare/v0.11.9…main).
* copilot: AI-related configuration refined.
* `0.12.0.dev1`: `0.11.9` splitting on cmd and lib components done.
* `0.12.0.dev2`: reached feature parity with `0.11.9`.
* `0.12.0.dev3`: restored colored output to CLI (colorama integration).
* `0.12.0.dev4` / `multigit-lib 0.0.2.dev2`: restored real-time per-repository output through a library iterator; repository-level errors are rendered as `ERROR` results and do not stop remaining repositories.
* `multigit-lib 0.0.2.dev3`: published the follow-up library development release to TestPyPI.
* `0.12.0.dev5`: published the isolated CLI distribution to TestPyPI; it depends on `multigit-lib>=0.0.2.dev3,<1`. Post-publication quality acceptance checks passed and Dev5 final closeout is complete.
* `multigit-lib 0.0.2.dev4`: library surface narrowed to per-repository Git operations; CLI owns configuration parsing and recursive workflow. Published to TestPyPI.
* `multigit 0.12.0.dev6`: CLI-owned configuration/orchestration release depending on `multigit-lib>=0.0.2.dev4,<1`. Published to TestPyPI.
* Dev6 retired the root Python distribution and removed repository-root `src/`; the root Makefile now orchestrates components only.
* `0.12.0.dev7`: added offline regression tests for recursive subrepos discovery and self-update behavior.
* Dev8 development metadata and closeout: `multigit-lib==1.0.0.dev1` and `multigit==0.12.0.dev8`; the CLI requires `multigit-lib>=1.0.0.dev1,<2`. Dev8 release-readiness gates passed and the stage is closed after review. Both prereleases are published to TestPyPI: [multigit-lib 1.0.0.dev1](https://test.pypi.org/project/multigit-lib/1.0.0.dev1/) and [multigit 0.12.0.dev8](https://test.pypi.org/project/multigit/0.12.0.dev8/). No runtime behavior or public import namespace changed.
* Dev9 implementation is complete for final architecture and legacy closure. Source metadata uses `multigit-lib==1.0.0.dev2` and `multigit==0.12.0.dev9`, with CLI dependency `multigit-lib>=1.0.0.dev2,<2`.
* Stage 3 removed process-level execution residue from the library and verified the library-only and CLI-plus-library package boundaries.
* Stage 4 normalized component test/build Makefiles and root orchestration; the `--help`, `--version`, `--status`, `--run`, and subrepos behavior remain covered.
* Stage 5 aligned current-facing READMEs and Sphinx documentation.
* Stage 6 passed root tests/build/docs, package separation checks, and disposable installs.
* Stage 7 is complete and the owner approved the Dev9 status. Dev9 is closed.
* After closeout, Dev9 artifacts were published to TestPyPI: `multigit-lib==1.0.0.dev2` and `multigit==0.12.0.dev9`. No production PyPI or workflow change occurred.

## 0.11.9 (2026-MAY-31)
* Differences from [previous tag](/../../compare/v0.11.8…v0.11.9).
* Build system refactored so it's hatch-only now.
* Subrepofile class doesn't print to STDOUT anymore; it rises exceptions instead.
* copilot: added basic support for copilot-aided development.
* tests framework: tests requiring on-line access to remote repositories updated to use off-line mockups.

## 0.11.8 (2024-MAY-25)
* Differences from [previous tag](/../../compare/v0.11.7…v0.11.8).
* **BUGS:**
  * [#13](/../../issues/13): multigit properly checks out commits.

## 0.11.7 (2024-MAY-24)
* Differences from [previous tag](/../../compare/v0.11.6…v0.11.7).
* Code and metadata refactoring for an easier *"libraryzing"* in the future.
  * Subrepos file's default name is now defined at main() so it can be overwritten when using this code in library mode.
* Refactoring so Makefile, pyproject.toml are at the repository's root.
* Tests refactored so they go into subdirectories by "main" feature.
* Makefile: added 'date' target (shows date in CHANGELOG-compatible format).
* Sphinx docs: GitHub action refactored so documentation is only published on tags.
* Added the ability to process the "root" repository without enter an infinite loop.

## 0.11.6 (2024-MAR-10)
* Differences from [previous tag](/../../compare/v0.11.5…v0.11.6).
* [#11](/../../issues/11) BUG CORRECTED: multigit tracks commit instead of branch.
* All build config moved to [pyproject.toml](./src/pyproject.toml)
* Build system moved from setuptools to hatchling.
* Dependencies fully relaxed (no versions defined).
* Preliminary support for a demonstration/development docker container.

## 0.11.5 (2023-OCT-21)
* Differences from [previous tag](/../../compare/v0.11.4-2…v0.11.5).
* Found the way for KDevelop to show '.github' dir on project view.
* BME files added to .gitattributes (as BASH type).
* setup.py deleted as it's needed no more along setuptools.
* setup.cfg declared UTF-8.
* Development dependencies relaxed.
* [#9](https://github.com/jmnavarrol/python-multigit/issues/9) BUG CORRECTED: uncontrolled error when requested a branch which exists locally but not on remote.

## 0.11.4-2
* A github action now [publishes Sphinx-based code documentation to GitHub Pages](https://jmnavarrol.github.io/python-multigit/).
* Build environment refactoring to support this new feature.

## 0.11.4-1
* [#8](https://github.com/jmnavarrol/python-multigit/issues/8): [setup.cfg](./src/setup.cfg) updated so it can manage different dependencies depending on running Python version.
