# Usage Guide

This guide covers the core functionalities of `oeis-code`.

## Getting Sequence Terms

The primary interface is the `get()` function. It evaluates the sequence at a given index.

```python
from oeis_code import get

# Get the 10th Fibonacci number
val = get("A000045", 10)
print(val)  # 55
```

## Adding Sequences

To add a sequence, create a module in `src/oeis_code/sequences/` and
register its function. `get()` always calls it with a `backend`
argument, so the function must accept one, even if it only has a Python
path:

```python
from functools import lru_cache
from typing import Literal

from ..registry import register


@register("A000045")
@lru_cache(maxsize=128)
def sequence(n: int, backend: Literal["python", "pari"] = "python") -> int:
    if n < 0:  # below the OEIS offset
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Indices below the offset of the sequence in the OEIS raise `ValueError`.

## Backends

With `backend="auto"` (the default), `get()` uses PARI/GP through
`cypari2` when it can be imported, and pure Python otherwise. Both give
the same terms; pass `backend="python"` or `backend="pari"` to choose
one. Install the backend with `pip install "oeis-code[pari]"` (see the
README for the system packages that PARI/GP needs).
