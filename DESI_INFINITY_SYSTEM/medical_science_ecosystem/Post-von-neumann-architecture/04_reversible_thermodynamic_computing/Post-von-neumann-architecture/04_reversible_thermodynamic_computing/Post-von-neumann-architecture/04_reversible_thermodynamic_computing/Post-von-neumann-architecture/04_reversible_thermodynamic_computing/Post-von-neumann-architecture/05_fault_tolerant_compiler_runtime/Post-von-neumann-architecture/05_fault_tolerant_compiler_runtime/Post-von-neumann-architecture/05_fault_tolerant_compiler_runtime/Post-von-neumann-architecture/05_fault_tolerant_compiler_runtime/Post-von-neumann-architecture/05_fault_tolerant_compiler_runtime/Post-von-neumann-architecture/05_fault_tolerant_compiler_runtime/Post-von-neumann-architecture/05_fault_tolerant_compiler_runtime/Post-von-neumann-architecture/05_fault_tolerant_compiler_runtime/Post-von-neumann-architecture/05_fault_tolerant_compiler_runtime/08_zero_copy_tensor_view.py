"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Strided slice descriptor avoiding unnecessary buffer duplication.
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class TensorView:
    shape: Tuple[int, ...]
    strides: Tuple[int, ...]
    offset: int = 0
