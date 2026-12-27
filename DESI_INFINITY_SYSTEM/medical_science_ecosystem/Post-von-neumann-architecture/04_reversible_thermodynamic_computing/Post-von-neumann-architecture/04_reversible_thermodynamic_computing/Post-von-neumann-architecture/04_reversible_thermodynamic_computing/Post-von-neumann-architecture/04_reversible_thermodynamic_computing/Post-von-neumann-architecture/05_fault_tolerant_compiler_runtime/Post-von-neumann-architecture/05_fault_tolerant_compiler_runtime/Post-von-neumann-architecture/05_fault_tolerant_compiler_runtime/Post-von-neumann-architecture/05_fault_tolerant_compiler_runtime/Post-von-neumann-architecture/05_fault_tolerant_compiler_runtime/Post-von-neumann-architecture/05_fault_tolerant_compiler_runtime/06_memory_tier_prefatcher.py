"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Computes working-set promotion thresholds across HBM, CXL pools, and NVMe.
"""

from typing import Dict


def choose_memory_tier(working_set_gb: float, hbm_free_gb: float, cxl_free_gb: float) -> Dict[str, str]:
    if working_set_gb <= hbm_free_gb:
        tier = "HBM_LOCAL"
    elif working_set_gb <= hbm_free_gb + cxl_free_gb:
        tier = "CXL_SHARED_POOL"
    else:
        tier = "NVME_STREAMING"
    return {"tier": tier}
