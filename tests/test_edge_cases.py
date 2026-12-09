# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Enrique Pérez Herrero

"""Indices below the OEIS offset, exactness for large n, errors."""

from math import isqrt

import pytest

from oeis_code import get
from oeis_code.backends import pari as pari_backend

BACKENDS = ["python", "auto"]

# First index below the OEIS offset of each sequence.
BELOW_OFFSET = {
    "A000040": 0,
    "A000045": -1,
    "A000120": -1,
    "A000201": 0,
    "A016993": -1,
    "A017053": -1,
    "A066096": -1,
    "A109261": 0,
}


@pytest.mark.parametrize("backend", BACKENDS)
@pytest.mark.parametrize("seq_id", sorted(BELOW_OFFSET))
def test_index_below_offset_raises(seq_id, backend):
    """An index below the OEIS offset raises ValueError."""
    with pytest.raises(ValueError):
        get(seq_id, BELOW_OFFSET[seq_id], backend=backend)


@pytest.mark.parametrize("seq_id", ["A000201", "A066096"])
@pytest.mark.parametrize("n", [10**15, 10**16 + 2, 10**30 + 7])
def test_lower_wythoff_exact_for_large_n(seq_id, n):
    """floor(n*phi) is exact where a float phi is not."""
    assert get(seq_id, n, backend="python") == (n + isqrt(5 * n * n)) // 2


def test_pari_missing_message(monkeypatch):
    """Without cypari2 the backend raises ImportError, not TypeError."""
    monkeypatch.setattr(pari_backend, "AVAILABLE", False)
    with pytest.raises(ImportError, match="cypari2"):
        pari_backend.prime(3)
