import unittest
import re
import importlib

import multigit_lib


class TestMultigitLibSmoke(unittest.TestCase):
    def test_import_works(self):
        self.assertIsNotNone(multigit_lib)

    def test_version(self):
        version = multigit_lib.__version__
        self.assertIsInstance(version, str)
        self.assertEqual(version, "1.0.0.dev1")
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


if __name__ == "__main__":
    unittest.main()
