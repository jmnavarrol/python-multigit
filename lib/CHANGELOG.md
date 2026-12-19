# CHANGELOG

## 1.0.0.dev3 (2026-DEC-19 Dev10 TestPyPI release)
* Published the Dev10 library release for the stable 1.x split line.
* Retains `multigit_lib` and `Gitrepo` as the public library API.
* Offline library tests, builds, docs, package boundaries, and disposable installs pass in the local acceptance gate.
* Published to TestPyPI: https://test.pypi.org/project/multigit-lib/1.0.0.dev3/

## 1.0.0.dev2 (2026-DEC-19 Dev9 TestPyPI release)
* Removed the remaining process-level script execution residue from `Gitrepo`; the library now exposes only reusable repository operations and public package metadata.
* Finalized and published the Dev9 library release for the `1.0.0.dev2` prerelease line.
* Dev9 acceptance passed library tests, builds, Sphinx HTML/link-check, and library-only disposable installation.
* Published to TestPyPI: https://test.pypi.org/project/multigit-lib/1.0.0.dev2/

## 1.0.0.dev1 (2026-DEC-19 Dev8 TestPyPI release)
* Prepared the stable 1.x release line while retaining the `multigit_lib` public import namespace.
* The Dev8 CLI release requires `multigit-lib>=1.0.0.dev1,<2`.
* No library runtime behavior or public API changed.
* Published to TestPyPI: https://test.pypi.org/project/multigit-lib/1.0.0.dev1/

## 0.0.2.dev4 (2026-NOV-01)
* Library API is limited to per-repository Git operations over normalized native configuration objects; config parsing and recursive `subrepos` discovery belong to the CLI.
* Published to TestPyPI: https://test.pypi.org/project/multigit-lib/0.0.2.dev4/

## 0.0.2.dev2 (2026-SEP-05)
* Differences from [0.0.2.dev1 publication commit](/../../compare/7a31073d9c7028374296d5db8b6d0b90901ccdc2...2e839c33bd48b6127071a7d0773b0544dec203ae).
* Synchronous iterator-based processing added with per-repository `ERROR` results and continued traversal after repository-level failures.
* Published to TestPyPI: https://test.pypi.org/project/multigit-lib/0.0.2.dev2/
  
## 0.0.2.dev1 (2026-JUN-28)
* Differences from [0.0.1.dev1 publication commit](/../../compare/fbb7409d848f1a2278eb05ad60200cc680aa1ffc...039eeac5b2efef6f94e28d16d7b67f577d89d86d).
* Bumped version to 0.0.2.dev1 to avoid clashing with a higher previous version.
* TestPyPI publication checklist for this version is tracked in `lib/docs/testpypi_release_checklist_dev1.rst`.

## 0.0.1.dev2 (2026-JUN-28)
* Differences from [0.0.1.dev1 publication commit](/../../compare/8d53bf5c0e9303841a6e514ee5291d6452f92338...fbb7409d848f1a2278eb05ad60200cc680aa1ffc).
* Library functional parity with legacy behavior is now achieved for the stage scope, including representative status/update/error scenarios validated by copied ownership tests plus explicit legacy-vs-lib parity tests.
* Release-readiness gates are green in `lib`: expanded offline tests (including parity suite), documentation build, packaging build, and clean local artifact install validation.
* Migration-start declaration gate is closed: root legacy test lane still passes unchanged, and legacy trees under `src/multigit` and `src/tests` remain intact.
* TestPyPI publication bundle/checklist for `0.0.1.dev2` is prepared in `lib/docs/testpypi_release_checklist_dev2.rst`.

## 0.0.1.dev1 (2026-JUN-27)
* Publication reference commit: [8d53bf5c0e93](/../../commit/8d53bf5c0e9303841a6e514ee5291d6452f92338) (tip of `splitting-plan` at publication time).
* Initial pre-release PoC track published to TestPyPI for the future library split.
* Transitional import package name is `multigit_lib` to avoid collision with the current `multigit` runtime package.
* Minimal `multigit-lib` PoC scaffold added under `lib/`.
* Packaging metadata uses hatchling with version sourced from `src/multigit_lib/__init__.py`.
* Offline unittest smoke checks added for import and version validation.
* Component-local Sphinx docs and recursive Makefile doc target added.
* Build and doc/test workflows validated locally.
* Isolated installability checks confirmed no `multigit` shell command is exposed by the library package.
* Coexistence checks confirmed `multigit_lib` does not shadow the production `multigit` package.
* Clean virtualenv install smoke validation from TestPyPI confirmed import and `__version__ = 0.0.1.dev1`.
* No business logic has been migrated from `src/multigit` in this milestone yet.
