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
Reusable Python library for multigit repository operations.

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

For an end-to-end example, the `multigit` command-line application uses this
library to perform per-repository status and update operations. The related
documentation and source are available in the
`project repository <https://github.com/jmnavarrol/python-multigit>`_.

**Classes:**
 * :ref:`Gitrepo<gitrepo>`: manages a single git repository as per the requested configuration.

Library Responsibilities
========================

The ``multigit-lib`` distribution owns per-repository Git status and update operations. It accepts normalized native repository configuration and does not read YAML files, discover ``subrepos`` files, or recurse through directory trees.

The Python import namespace is ``multigit_lib``. The public API is
``Gitrepo`` and ``__version__``.

Offline component tests cover repository status and update behavior, package import, and version exposure. Local Git fixtures keep the default suite offline.

Current Component Status
========================

* The published TestPyPI library release is ``multigit-lib==1.0.0.dev3``.
* Historical Dev9 release: ``multigit-lib==1.0.0.dev2``.
* The public import namespace remains ``multigit_lib``.
* The repository component owns per-repository status/update operations, its tests, documentation, package metadata, and build artifacts.
* The published package page is `multigit-lib 1.0.0.dev3 <https://test.pypi.org/project/multigit-lib/1.0.0.dev3/>`_.
* Production PyPI publication remains blocked pending split-completion approval.
* CI workflow hardening is deferred to a later maintenance effort; local quality and installation checks remain the current release gates.
