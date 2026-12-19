# multigit CLI

This component is the `multigit` command-line distribution. Its Python package
is `multigit_cli`; it owns `subrepos` file discovery, YAML parsing, recursive
workflow, output rendering, and command exit codes. It uses the separately
installed `multigit-lib` distribution (import package `multigit_lib`) for
per-repository Git operations.

The current release version is `multigit==0.12.0.dev8`, with the CLI
dependency contract `multigit-lib>=1.0.0.dev1,<2`. It is published to
TestPyPI: https://test.pypi.org/project/multigit/0.12.0.dev8/
