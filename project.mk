# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Enrique Pérez Herrero
# Project-specific make settings and targets (the repo owns this file).
# The Makefile (managed by the template) includes it first, so any
# *_CMD set here replaces the default for KIND=python; set it empty
# to mark a target as not applicable. Extra targets: add "## help".

# The PARI/GP backend and the test tools are extras, not groups.
SETUP_CMD   := uv sync --extra pari --extra dev
DOCS_CMD    := uv run --extra docs mkdocs build --strict
# The version lives in src/oeis_code/__init__.py (setuptools dynamic).
VERSION_CMD := sed -i -E 's/^__version__ = ".*"/__version__ = "$(VERSION)"/' \
               src/oeis_code/__init__.py
# REUSE 3.3: every file with its licence and copyright (CON-COD-001-R031)
LINT_CMD    := uv run ruff format --check . && uv run ruff check . && \
               uvx reuse lint -q
