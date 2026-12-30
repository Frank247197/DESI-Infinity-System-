"""Machine-learning experiment metadata and reproducibility."""

import json
import random
import uuid
from datetime import datetime, timezone


class MLExperimentManager:

    def __init__(self):
        self.experiments = {}

    def create(self, name, parameters, seed=42):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Experiment name is required.")

        if not isinstance(parameters, dict):
            raise TypeError("Parameters must be a dictionary.")

        json.dumps(parameters, allow_nan=False)

        experiment_id = str(uuid.uuid4())

        record = {
            "id": experiment_id,
            "name": name.strip(),
            "parameters": dict(parameters),
            "seed": int(seed),
            "status": "created",
            "metrics": {},
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        self.experiments[experiment_id] = record
        return dict(record)

    def start(self, experiment_id):
        record = self._get(experiment_id)

        if record["status"] != "created":
            raise ValueError("Experiment cannot be started.")

        random.seed(record["seed"])
        record["status"] = "running"
        return dict(record)

    def record_metrics(self, experiment_id, metrics):
        record = self._get(experiment_id)

        if record["status"] != "running":
            raise ValueError("Experiment is not running.")

        if not isinstance(metrics, dict):
            raise TypeError("Metrics must be a dictionary.")

        for key, value in metrics.items():
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"Invalid metric: {key}")

            if value != value or value in (float("inf"), float("-inf")):
                raise ValueError(f"Non-finite metric: {key}")

        record["metrics"].update(metrics)
        return dict(record)

    def finish(self, experiment_id):
        record = self._get(experiment_id)

        if record["status"] != "running":
            raise ValueError("Experiment is not running.")

        record["status"] = "completed"
        return dict(record)

    def _get(self, experiment_id):
        if experiment_id not in self.experiments:
            raise KeyError("Experiment not found.")

        return self.experiments[experiment_id]

    def health_check(self):
        return isinstance(self.experiments, dict)
