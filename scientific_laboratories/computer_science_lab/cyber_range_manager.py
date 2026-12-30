"""Controlled cybersecurity training-range registry.

This module manages authorised exercise scope and records.
It does not scan, exploit, attack, or execute code against targets.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import ipaddress
import uuid


@dataclass
class RangeExercise:
    name: str
    authorised_by: str
    permitted_networks: list[str]
    exercise_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: str = "registered"
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


class CyberRangeManager:

    def __init__(self):
        self.exercises = {}

    @staticmethod
    def _validate_networks(networks):
        if not isinstance(networks, list) or not networks:
            raise ValueError("At least one authorised network is required.")

        validated = []

        for network in networks:
            parsed = ipaddress.ip_network(network, strict=False)

            if parsed.is_global:
                raise ValueError(
                    "Public networks require a separate formal approval process."
                )

            validated.append(str(parsed))

        return validated

    def register(self, name, authorised_by, permitted_networks):
        if not name or not authorised_by:
            raise ValueError("Exercise name and authoriser are required.")

        networks = self._validate_networks(permitted_networks)

        exercise = RangeExercise(
            name=name,
            authorised_by=authorised_by,
            permitted_networks=networks,
        )

        self.exercises[exercise.exercise_id] = exercise
        return exercise

    def activate(self, exercise_id):
        exercise = self._get(exercise_id)

        if exercise.status != "registered":
            raise ValueError("Exercise cannot be activated.")

        exercise.status = "active"
        return exercise

    def close(self, exercise_id):
        exercise = self._get(exercise_id)

        if exercise.status != "active":
            raise ValueError("Only active exercises can be closed.")

        exercise.status = "closed"
        return exercise

    def _get(self, exercise_id):
        if exercise_id not in self.exercises:
            raise KeyError("Exercise not found.")

        return self.exercises[exercise_id]

    def health_check(self):
        return isinstance(self.exercises, dict)
