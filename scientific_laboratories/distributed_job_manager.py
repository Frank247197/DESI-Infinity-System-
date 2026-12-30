
"""Distributed job lifecycle and coordination metadata."""

from dataclasses import dataclass
from datetime import datetime, timezone
from uuid import uuid4


@dataclass
class DistributedJob:
    job_id: str
    name: str
    owner: str
    state: str
    worker: str = ""


class DistributedJobManager:
    TRANSITIONS = {
        "QUEUED": {"ASSIGNED", "CANCELLED"},
        "ASSIGNED": {"RUNNING", "FAILED", "CANCELLED"},
        "RUNNING": {"COMPLETED", "FAILED", "CANCELLED"},
        "COMPLETED": set(),
        "FAILED": set(),
        "CANCELLED": set()
    }

    def __init__(self):
        self.jobs = {}
        self.events = []

    def submit(self, name, owner):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Job name is required.")
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Job owner is required.")

        job = DistributedJob(
            job_id=str(uuid4()),
            name=name.strip(),
            owner=owner.strip(),
            state="QUEUED"
        )
        self.jobs[job.job_id] = job
        self._event(job, "SUBMITTED")
        return job

    def assign(self, job_id, worker):
        if not isinstance(worker, str) or not worker.strip():
            raise ValueError("Worker identifier is required.")

        job = self.get(job_id)
        self._transition(job, "ASSIGNED")
        job.worker = worker.strip()
        self._event(job, "ASSIGNED")
        return job

    def transition(self, job_id, state):
        job = self.get(job_id)
        self._transition(job, state)
        self._event(job, state)
        return job

    def _transition(self, job, state):
        if state not in self.TRANSITIONS.get(job.state, set()):
            raise ValueError("Invalid job state transition.")
        job.state = state

    def _event(self, job, action):
        self.events.append({
            "job_id": job.job_id,
            "action": action,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

    def get(self, job_id):
        if job_id not in self.jobs:
            raise KeyError("Job not found.")
        return self.jobs[job_id]
