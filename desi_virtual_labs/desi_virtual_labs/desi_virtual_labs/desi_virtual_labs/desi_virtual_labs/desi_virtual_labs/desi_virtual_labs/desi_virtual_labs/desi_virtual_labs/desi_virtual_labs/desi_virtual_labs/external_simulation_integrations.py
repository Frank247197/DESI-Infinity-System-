
"""
DESI∞ EXTERNAL SIMULATION INTEGRATIONS
Batch 2 | Integration Layer
"""

from abc import ABC, abstractmethod
from typing import Any


class SimulationAdapter(ABC):

    @abstractmethod
    def execute(self, experiment: str, parameters: dict) -> dict:
        pass

    @abstractmethod
    def health_check(self) -> bool:
        pass


class LocalSimulationAdapter(SimulationAdapter):

    def __init__(self, engine):
        self.engine = engine

    def execute(self, experiment: str, parameters: dict) -> dict:

        method = getattr(self.engine, experiment, None)

        if method is None or not callable(method):
            raise ValueError(
                f"Simulation method not found: {experiment}"
            )

        result = method(**parameters)

        if hasattr(result, "to_dict"):
            return result.to_dict()

        return result

    def health_check(self) -> bool:
        return self.engine is not None


class ExternalSimulationRegistry:

    def __init__(self):
        self.adapters = {}

    def register(self, name: str, adapter: SimulationAdapter):

        if not name or not isinstance(adapter, SimulationAdapter):
            raise ValueError("A valid name and adapter are required.")

        if name in self.adapters:
            raise ValueError(f"Adapter already registered: {name}")

        self.adapters[name] = adapter

        return True

    def unregister(self, name: str):

        if name not in self.adapters:
            return False

        del self.adapters[name]
        return True

    def execute(
        self,
        name: str,
        experiment: str,
        parameters: dict
    ) -> dict:

        if name not in self.adapters:
            raise ValueError(f"Unknown simulation adapter: {name}")

        adapter = self.adapters[name]

        if not adapter.health_check():
            raise RuntimeError("Simulation adapter is unavailable.")

        return adapter.execute(experiment, parameters)

    def list_adapters(self) -> list:

        return [
            {
                "name": name,
                "available": adapter.health_check()
            }
            for name, adapter in self.adapters.items()
        ]


class IntegrationManager:

    def __init__(self):
        self.registry = ExternalSimulationRegistry()

    def connect_local_engine(self, name: str, engine: Any):

        adapter = LocalSimulationAdapter(engine)

        return self.registry.register(name, adapter)

    def run_simulation(
        self, engine_name, experiment, parameters
    ):

        return self.registry.execute(
            engine_name,
            experiment,
            parameters
        )


if __name__ == "__main__":

    from physics_simulation_engine import PhysicsSimulationEngine

    manager = IntegrationManager()

    manager.connect_local_engine(
        "physics",
        PhysicsSimulationEngine()
    )

    result = manager.run_simulation(
        "physics",
        "calculate_force",
        {"mass": 10, "acceleration": 5}
    )

    print("DESI∞ INTEGRATION TEST")
    print(result)
    print(manager.registry.list_adapters())
