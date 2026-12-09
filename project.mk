# (c) oeis-code 2026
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
