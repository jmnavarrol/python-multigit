import os
import sys

sys.path.insert(0, os.path.abspath('../src'))

from multigit_cli import __version__

project = 'multigit CLI'
author = 'Jesús M. Navarro'
release = __version__

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
]

master_doc = 'index'
exclude_patterns = ['_build']
html_theme = 'alabaster'
