"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Priority-aware job queue for ATLAS runtime workers.
"""

from typing import List, Tuple


def schedule_jobs(jobs: List[Tuple[str, int]]) -> List[str]:
    return [job_id for job_id, _ in sorted(jobs, key=lambda item: (-item[1], item[0]))]
