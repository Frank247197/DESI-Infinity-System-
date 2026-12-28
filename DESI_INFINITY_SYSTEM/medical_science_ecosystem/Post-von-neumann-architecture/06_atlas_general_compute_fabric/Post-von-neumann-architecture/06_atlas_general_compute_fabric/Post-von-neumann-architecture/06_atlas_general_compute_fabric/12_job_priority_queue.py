"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Deterministic priority scheduler for general ATLAS compute jobs.
"""

from typing import List, Tuple


def order_jobs(jobs: List[Tuple[str, int]]) -> List[str]:
    ordered = sorted(jobs, key=lambda item: (-item[1], item[0]))
    return [job_id for job_id, _ in ordered]
