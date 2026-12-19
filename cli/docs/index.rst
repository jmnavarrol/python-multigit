multigit CLI documentation
==========================

This directory contains the documentation for the independently packaged
``multigit`` CLI distribution.

This package is built and tested as a standalone CLI component. The library
boundary remains the separate ``multigit-lib`` distribution, while the root
is a control plane for shared guidance and recursive orchestration; the legacy
root distribution has been retired.

Package and dependency contract
-------------------------------

The CLI distribution is named ``multigit`` and imports as ``multigit_cli``;
it provides the ``multigit`` command. The reusable library distribution is
``multigit-lib`` and imports as ``multigit_lib``. The published TestPyPI pair is ``multigit==0.12.0.dev10`` and
``multigit-lib==1.0.0.dev3``. CLI metadata requires
``multigit-lib>=1.0.0.dev3,<2`` through the installed library interface.
Historical Dev9 releases were ``multigit==0.12.0.dev9`` and
``multigit-lib==1.0.0.dev2``.

Command entry point
-------------------

.. autofunction:: multigit_cli.__main__.main

Subrepos file loading
---------------------

.. automodule:: multigit_cli.subrepofile
   :members:
   :undoc-members:

Recursive CLI workflow
----------------------

.. automodule:: multigit_cli.subrepos_orchestration
   :members:
   :undoc-members:

Command modes
-------------

The options are mutually exclusive. ``--help`` displays usage, ``--version``
prints the installed CLI version, ``--status`` reports repository states, and
``--run`` updates the repositories described by ``subrepos`` files.

.. code-block:: console

   multigit --help
   multigit --version
   multigit --status
   multigit --run

.. toctree::
   :maxdepth: 1
   :caption: Contents:

