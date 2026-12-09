# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- A `Makefile` from the project template (`make help`, `setup`,
  `format`, `lint`, `test`, `check`, `docs`, `build`, `clean`,
  `release`) and `uv.lock`.
- REUSE 3.3 compliance: `LICENSES/`, `REUSE.toml` for the files that
  cannot carry a header, and `reuse lint` in `make lint` and in CI.
- Tests for indices below the OEIS offset, large-index exactness and
  the missing-PARI message (`tests/test_edge_cases.py`).

### Changed

- The `pari` extra installs cypari2 2.2.3 or later on Python 3.12 and
  later (it was held below 2.2, which has no wheels for 3.13 and 3.14);
  Python 3.10 and 3.11 keep cypari2 2.1.
- `get(..., backend="auto")` uses PARI/GP when cypari2 can be imported
  and Python otherwise; it no longer hides a PARI error by retrying in
  Python.
- The `dev` extra needs twine 6.2 or later (metadata 2.4).
- The README shows five badges (PyPI, CI, Python, licence,
  documentation), and its licence link works on PyPI.
- The code keeps to 79 characters per line and 72 in comments and
  docstrings (ruff `line-length = 79`, `max-doc-length = 72`). Nothing
  changes for users.
- Docs: add the missing javascripts/mathjax.js, the logo as
  theme.icon.logo and a real favicon (assets/favicon.svg), no Google
  Fonts (font: false) and no polyfill.io. The usage guide shows a
  sequence that `get()` can call (it must accept `backend`).

### Fixed

- Without cypari2, the PARI/GP backend raised `TypeError` instead of
  its `ImportError` with installation help.
- A000201 and A066096 in pure Python were wrong from n ~ 10^15 (float
  phi); they are now exact for any n.
- An index below the OEIS offset raises `ValueError` in every sequence
  and backend: `get("A000040", 0)` returned 2, and negative indices
  gave wrong terms.

### Removed

- **INCOMPATIBLE:** Python 3.9 is no longer supported; oeis-code needs
  Python 3.10 or later. 3.9 reached its end of life in October 2025, and
  CI can no longer install it. CI now tests Python 3.10 to 3.14.

## [0.1.0] - 2026-04-28

### Added
- Initial release of `oeis-code`.
- Core `get(seq_id, n, backend)` API for retrieving OEIS sequence terms.
- Sequence registry with `@register` decorator.
- Python and PARI/GP dual-backend architecture (`backend="auto"` / `"python"` / `"pari"`).
- Implemented sequences:
  - **A000040** — Prime numbers.
  - **A000045** — Fibonacci numbers.
  - **A000120** — 1's-counting sequence (Hamming weight).
  - **A016993** — `a(n) = 7n + 1`.
  - **A017053** — `a(n) = 7n + 6`.
  - **A066096** — Lower Wythoff sequence (`floor(n·φ)`).
- `utils.math` module with `is_prime` and `fibonacci_term` helpers.
- Full CI with GitHub Actions (multi-Python matrix, ruff lint, codecov).
- MkDocs Material documentation deployed to GitHub Pages.
- SPDX license headers across all source files.

[Unreleased]: https://github.com/oeistools/oeis-code/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/oeistools/oeis-code/releases/tag/v0.1.0
