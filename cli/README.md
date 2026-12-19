# multigit CLI

This component is the `multigit` command-line distribution. Its Python package
is `multigit_cli`; it owns `subrepos` file discovery, YAML parsing, recursive
workflow, output rendering, and command exit codes. It uses the separately
installed `multigit-lib` distribution (import package `multigit_lib`) for
per-repository Git operations.

The published TestPyPI release is `multigit==0.12.0.dev10`, with the CLI
dependency contract `multigit-lib>=1.0.0.dev3,<2`:
https://test.pypi.org/project/multigit/0.12.0.dev10/

Historical Dev9 used `multigit==0.12.0.dev9` and
`multigit-lib>=1.0.0.dev2,<2`.
