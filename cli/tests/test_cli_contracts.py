import importlib
import io
import re
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from packaging.requirements import Requirement
from packaging.version import Version

import multigit_lib


class TestCliPackageContracts(unittest.TestCase):
    def test_cli_package_exposes_version(self):
        module = importlib.import_module('multigit_cli')
        self.assertTrue(hasattr(module, '__version__'))
        self.assertEqual(module.__version__, '0.12.0.dev10')

    def test_cli_requires_current_library_prerelease(self):
        pyproject = Path(__file__).resolve().parents[1] / 'pyproject.toml'
        match = re.search(
            r"""(?m)^\s*["'](multigit-lib[^"']+)["'],?\s*$""",
            pyproject.read_text(encoding='utf-8'),
        )
        if match is None:
            self.fail("CLI library dependency was not found in pyproject.toml")

        requirement = Requirement(match.group(1))
        current_version = Version(multigit_lib.__version__)
        expected_version = Version('1.0.0.dev3')
        self.assertEqual(current_version, expected_version)
        self.assertEqual(
            {
                (specifier.operator, str(specifier.version))
                for specifier in requirement.specifier
            },
            {('>=', str(expected_version)), ('<', '2')},
        )
        self.assertTrue(
            requirement.specifier.contains(str(expected_version), prereleases=True)
        )
        self.assertFalse(
            requirement.specifier.contains('1.0.0.dev0', prereleases=True)
        )

    def test_cli_entrypoint_is_importable(self):
        module = importlib.import_module('multigit_cli.__main__')
        self.assertTrue(callable(module.main))

    def test_main_reports_version_and_help(self):
        module = importlib.import_module('multigit_cli.__main__')

        version_buffer = io.StringIO()
        with redirect_stdout(version_buffer):
            result = module.main(['--version'])
        self.assertEqual(result, 0)
        self.assertIn(module.__version__, version_buffer.getvalue())

        help_buffer = io.StringIO()
        with redirect_stdout(help_buffer):
            result = module.main(['--help'])
        self.assertEqual(result, 0)
        self.assertIn('usage', help_buffer.getvalue().lower())

    def test_status_rendering_includes_requested_branch(self):
        rendering = importlib.import_module('multigit_cli.cli_rendering')
        subrepo = {
            'path': '/tmp/example-repo',
            'repo': 'example-origin',
            'gitref_type': 'branch',
            'branch': 'python-example',
            'status': 'UP_TO_DATE',
        }

        output = io.StringIO()
        with redirect_stdout(output):
            rendering.print_subrepo_status(subrepo)

        rendered = output.getvalue()
        self.assertIn('requested branch:', rendered)
        self.assertIn("'python-example'", rendered)

    def test_makefile_declares_concrete_build_outputs(self):
        makefile = (
            Path(__file__).resolve().parents[1] / 'Makefile'
        ).read_text(encoding='utf-8')

        self.assertIn('build: test doc $(SDIST_FILE) $(WHEEL_FILE)', makefile)
        self.assertIn('SDIST_FILE = $(DIST_DIR)/multigit-$(VERSION).tar.gz', makefile)
        self.assertIn('WHEEL_FILE = $(DIST_DIR)/multigit-$(VERSION)-py3-none-any.whl', makefile)
        self.assertIn('$(SDIST_FILE): $(BUILD_INPUTS)', makefile)
        self.assertIn('$(WHEEL_FILE): $(BUILD_INPUTS)', makefile)

    def test_root_makefile_declares_library_first_testpypi_orchestration(self):
        makefile = (
            Path(__file__).resolve().parents[2] / 'Makefile'
        ).read_text(encoding='utf-8')

        self.assertIn('upload-tmp: upload-tmp-cli', makefile)
        self.assertIn('upload-tmp-lib:', makefile)
        self.assertIn('$(MAKE) -C lib upload-tmp', makefile)
        self.assertIn('upload-tmp-cli: upload-tmp-lib', makefile)
        self.assertIn('$(MAKE) -C cli upload-tmp', makefile)

    def test_cli_makefile_preflights_exact_library_version_on_testpypi(self):
        makefile = (
            Path(__file__).resolve().parents[1] / 'Makefile'
        ).read_text(encoding='utf-8')

        self.assertIn('1.0.0.dev3', makefile)
        self.assertIn('test.pypi.org/simple', makefile)
        self.assertRegex(
            makefile,
            re.compile(r'-m pip download'),
        )
        self.assertIn('TESTPYPI_LIBRARY_SPEC = multigit-lib==$(TESTPYPI_LIBRARY_VERSION)', makefile)
        self.assertRegex(
            makefile,
            re.compile(r'upload-tmp: build preflight-tmp'),
        )


if __name__ == '__main__':
    unittest.main()