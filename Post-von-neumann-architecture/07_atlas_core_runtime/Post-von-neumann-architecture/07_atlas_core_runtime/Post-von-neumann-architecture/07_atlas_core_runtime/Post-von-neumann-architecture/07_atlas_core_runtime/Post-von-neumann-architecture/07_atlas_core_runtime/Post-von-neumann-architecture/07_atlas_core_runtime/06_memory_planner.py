"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Allocates buffers across local SRAM, CXL pools, and archival tiers.
"""

from typing import Dict


def plan_allocation(required_mb: float, sram_mb: float, cxl_mb: float) -> Dict[str, object]:
    if required_mb <= sram_mb:
        tier = "sram"
    elif required_mb <= sram_mb + cxl_mb:
        tier = "cxl_pool"
    else:
        tier = "archival_stream"
    return {"required_mb": required_mb, "tier": tier}
