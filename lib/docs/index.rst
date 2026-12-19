.. multigit-lib documentation master file.

.. toctree::
   :caption: Contents:
   :hidden:
   :maxdepth: 2

   genindex
   gitrepo
   api
   testpypi_release_checklist_dev1

multigit-lib documentation
==========================
multigit-lib script and module.

:package: multigit-lib |release|
:author: Jesús M. Navarro
:license: GNU General Public License v3.0
:source: https://github.com/jmnavarrol/python-multigit

.. automodule:: multigit_lib
  :noindex:
  :members:
  :undoc-members:
  :show-inheritance:

----

**multigit-lib** can also be used as an imported module.

**Classes:**
 * :ref:`Gitrepo<gitrepo>`: manages a single git repository as per the requested configuration.

Library Responsibilities
========================

The ``multigit-lib`` distribution owns per-repository Git status and update operations. It accepts normalized native repository configuration and does not read YAML files, discover ``subrepos`` files, or recurse through directory trees.

The Python import namespace is ``multigit_lib``. The CLI owns config-file discovery and parsing, recursive workflow, rendering, and exit-code decisions; it consumes ``Gitrepo`` through the installed library distribution.

Offline component tests cover repository status and update behavior, package import, and version exposure. Local Git fixtures keep the default suite offline.

Current Component Status
========================

* The latest CLI release is ``multigit==0.12.0.dev8``. It owns configuration discovery, YAML parsing, recursive workflows, rendering, and exit-code decisions.
* The latest library release is ``multigit-lib==1.0.0.dev1``. It owns per-repository Git status and update operations and imports as ``multigit_lib``.
* The CLI source metadata requires ``multigit-lib>=1.0.0.dev1,<2`` through the installed distribution interface.
* The repository root contains shared guidance and orchestration only; runtime code, tests, package metadata, and API docs are component-owned.
* The latest TestPyPI releases are ``multigit==0.12.0.dev8`` and ``multigit-lib==1.0.0.dev1``.
* Published package pages: `multigit-lib 1.0.0.dev1 <https://test.pypi.org/project/multigit-lib/1.0.0.dev1/>`_ and `multigit 0.12.0.dev8 <https://test.pypi.org/project/multigit/0.12.0.dev8/>`_.
* Production PyPI publication remains blocked pending split-completion approval.
* CI workflows are deferred until after production publication and the owner's manual post-release acceptance; local quality and installation checks gate the first split release.
