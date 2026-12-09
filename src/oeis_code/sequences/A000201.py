# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Enrique Pérez Herrero

"""
A000201 - Lower Wythoff sequence: floor(n*phi), phi = (1+sqrt(5))/2.

https://oeis.org/A000201
"""

from functools import lru_cache
from math import isqrt
from typing import Literal

from ..backends import pari as pari_backend
from ..registry import register


@register("A000201")
@lru_cache(maxsize=128)
def sequence(n: int, backend: Literal["python", "pari"] = "python") -> int:
    """
    Get the n-th term of the lower Wythoff sequence.

    a(n) = floor(n * phi), where phi = (1 + sqrt(5))/2.
    n must be >= 1.
    """
    if n < 1:
        raise ValueError("n must be >= 1")

    if backend == "pari" and pari_backend.AVAILABLE:
        return int(pari_backend.pari(f"({n} + sqrtint(5*{n}^2)) \\ 2"))

    # Exact: floor(n*phi) = (n + isqrt(5*n^2)) // 2; a float phi is
    # wrong from n ~ 10^15 on.
    return (n + isqrt(5 * n * n)) // 2
