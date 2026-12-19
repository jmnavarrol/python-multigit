SHELL := /bin/bash

PYTHON ?= python3
UPLOADER = python3 -m twine upload
PYPROJECT_FILE = pyproject.toml
README_FILE = README.md
PYTHON_FILES = $(shell find src -type f -name '*.py')
TEST_FILES = $(shell find tests -type f -name '*.py')
DOC_FILES = $(shell find docs -type f \( -name '*.rst' -o -name '*.py' -o -name 'Makefile' \))
VERSION = $(shell sed -nE 's/^__version__ = "([^"]+)"/\1/p' src/multigit_cli/__init__.py)
DIST_DIR = dist
DOC_OUTPUT = $(CURDIR)/docs/build/sphinx-doc
DOC_INDEX = $(DOC_OUTPUT)/html/index.html
SDIST_FILE = $(DIST_DIR)/multigit-$(VERSION).tar.gz
WHEEL_FILE = $(DIST_DIR)/multigit-$(VERSION)-py3-none-any.whl
BUILD_INPUTS = $(PYPROJECT_FILE) $(README_FILE) $(PYTHON_FILES) $(TEST_FILES)
DOC_INPUTS = $(DOC_FILES) $(PYTHON_FILES)
TESTPYPI_LIBRARY_VERSION = 1.0.0.dev3
TESTPYPI_LIBRARY_SPEC = multigit-lib==$(TESTPYPI_LIBRARY_VERSION)
TESTPYPI_INDEX = https://test.pypi.org/simple/
TESTPYPI_PREFLIGHT_DIR = $(CURDIR)/build/testpypi-preflight

# Style table
export C_BOLD := \033[1m
export C_GREEN := \033[1;32m
export C_NC := \033[0m

.PHONY: help targets test build doc preflight-tmp upload-tmp clean

help: targets

targets:
	@echo -e "${C_BOLD}Main targets are:${C_NC}"
	@echo -e "\t${C_BOLD}help | targets:${C_NC} show this menu."
	@echo -e "\t${C_BOLD}test:${C_NC} run the CLI unit tests."
	@echo -e "\t${C_BOLD}build:${C_NC} build the CLI package with hatchling after test/doc gates."
	@echo -e "\t${C_BOLD}doc:${C_NC} build the CLI Sphinx documentation."
	@echo -e "\t${C_BOLD}upload-tmp:${C_NC} upload CLI artifacts to TestPyPI."
# 	@echo -e "\t${C_BOLD}upload:${C_NC} upload CLI artifacts to PyPI."
	@echo -e "\t${C_BOLD}clean:${C_NC} remove CLI build artifacts."

test:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -p 'test_*.py' -v

build: test doc $(SDIST_FILE) $(WHEEL_FILE)

$(SDIST_FILE): $(BUILD_INPUTS)
	$(PYTHON) -m hatchling build --target sdist

$(WHEEL_FILE): $(BUILD_INPUTS)
	$(PYTHON) -m hatchling build --target wheel

doc: $(DOC_INDEX)

$(DOC_INDEX): $(DOC_INPUTS)
	sphinx-build -b html docs $(DOC_OUTPUT)/html
	sphinx-build -b linkcheck docs $(DOC_OUTPUT)/linkcheck

preflight-tmp:
	mkdir -p $(TESTPYPI_PREFLIGHT_DIR)
	$(PYTHON) -m pip download --disable-pip-version-check \
		--dest $(TESTPYPI_PREFLIGHT_DIR) \
		--only-binary=:all: \
		--index-url $(TESTPYPI_INDEX) \
		$(TESTPYPI_LIBRARY_SPEC)

upload-tmp: build preflight-tmp
	$(UPLOADER) --repository testpypi dist/*

# upload: build
# 	$(UPLOADER) --repository pypi dist/*

clean:
	rm -rf build dist *.egg-info
