import unittest
import re
import importlib
from pathlib import Path

import multigit_lib


class TestMultigitLibSmoke(unittest.TestCase):
    def test_import_works(self):
        self.assertIsNotNone(multigit_lib)

    def test_version(self):
        version = multigit_lib.__version__
        self.assertIsInstance(version, str)
        self.assertEqual(version, "1.0.0.dev3")
        self.assertNotEqual(version.strip(), "")
        self.assertRegex(
            version,
            re.compile(r"^\d+\.\d+\.\d+(?:(?:a|b|rc)\d+|\.(?:dev|post)\d+)?$"),
        )

    def test_documented_public_imports(self):
        from multigit_lib import Gitrepo, __version__

        self.assertIs(Gitrepo, multigit_lib.Gitrepo)
        self.assertEqual(__version__, multigit_lib.__version__)

    def test_public_surface_excludes_config_file_workflow(self):
        self.assertTrue(hasattr(multigit_lib, 'Gitrepo'))
        self.assertFalse(hasattr(multigit_lib, 'Subrepofile'))
        self.assertFalse(hasattr(multigit_lib, 'SubrepofileError'))
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('multigit_lib.subrepos_orchestration')

    def test_library_source_has_no_cli_process_boundary(self):
        library_root = Path(__file__).resolve().parents[1] / 'src' / 'multigit_lib'

        for source_file in library_root.glob('*.py'):
            source = source_file.read_text(encoding='utf-8')
            self.assertNotIn('sys.exit(', source)
            self.assertNotIn('import argparse', source)
            self.assertNotIn('import yaml', source)

    def test_makefile_declares_component_test_and_build_gates(self):
        makefile = (
            Path(__file__).resolve().parents[1] / 'Makefile'
        ).read_text(encoding='utf-8')

        self.assertIn('build: test doc $(SDIST_FILE) $(WHEEL_FILE)', makefile)
        self.assertIn('$(SDIST_FILE): $(BUILD_INPUTS)', makefile)
        self.assertIn('$(WHEEL_FILE): $(BUILD_INPUTS)', makefile)
        self.assertIn('BUILD_INPUTS = $(PYPROJECT_FILE) $(README_FILE) $(PYTHON_FILES) $(TEST_FILES)', makefile)


if __name__ == "__main__":
    unittest.main()
