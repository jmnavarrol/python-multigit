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
``multigit-lib`` and imports as ``multigit_lib``. The current Dev8 source
versions are ``multigit==0.12.0.dev8`` and ``multigit-lib==1.0.0.dev1``; they
have not been published to a package index. The CLI source metadata requires
``multigit-lib>=1.0.0.dev1,<2`` through the installed library interface.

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

