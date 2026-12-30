
"""High-performance computing resource allocation policy."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ComputeNode:
    node_id: str
    cpu_cores: int
    memory_gb: float
    gpu_count: int = 0


class HPCResourceManager:
    def __init__(self):
        self.nodes = {}
        self.allocations = {}

    def register_node(self, node):
        if node.node_id in self.nodes:
            raise ValueError("Node already registered.")

        if (
            isinstance(node.cpu_cores, bool)
            or not isinstance(node.cpu_cores, int)
            or node.cpu_cores < 1
        ):
            raise ValueError("CPU core count must be positive.")

        if (
            isinstance(node.memory_gb, bool)
            or not isinstance(node.memory_gb, (int, float))
            or node.memory_gb <= 0
        ):
            raise ValueError("Memory must be positive.")

        if (
            isinstance(node.gpu_count, bool)
            or not isinstance(node.gpu_count, int)
            or node.gpu_count < 0
        ):
            raise ValueError("GPU count cannot be negative.")

        self.nodes[node.node_id] = node
        self.allocations[node.node_id] = {
            "cpu": 0,
            "memory": 0.0,
            "gpu": 0
        }

    def allocate(self, node_id, cpu, memory_gb, gpu=0):
        if node_id not in self.nodes:
            raise KeyError("Unknown compute node.")

        node = self.nodes[node_id]
        current = self.allocations[node_id]

        if any(isinstance(v, bool) or not isinstance(v, int) for v in (cpu, gpu)):
            raise ValueError("CPU and GPU requests must be integers.")

        if (
            isinstance(memory_gb, bool)
            or not isinstance(memory_gb, (int, float))
            or cpu < 1 or gpu < 0 or memory_gb <= 0
        ):
            raise ValueError("Invalid resource request.")

        if current["cpu"] + cpu > node.cpu_cores:
            raise RuntimeError("Insufficient CPU capacity.")
        if current["memory"] + memory_gb > node.memory_gb:
            raise RuntimeError("Insufficient memory.")
        if current["gpu"] + gpu > node.gpu_count:
            raise RuntimeError("Insufficient GPU capacity.")

        current["cpu"] += cpu
        current["memory"] += float(memory_gb)
        current["gpu"] += gpu

        return dict(current)

    def release(self, node_id, cpu, memory_gb, gpu=0):
        if node_id not in self.nodes:
            raise KeyError("Unknown compute node.")

        current = self.allocations[node_id]

        if (
            any(isinstance(v, bool) or not isinstance(v, int) for v in (cpu, gpu))
            or cpu < 0 or gpu < 0
            or isinstance(memory_gb, bool)
            or not isinstance(memory_gb, (int, float))
            or memory_gb < 0
        ):
            raise ValueError("Invalid release request.")

        if (
            cpu > current["cpu"]
            or gpu > current["gpu"]
            or memory_gb > current["memory"]
        ):
            raise ValueError("Cannot release more resources than allocated.")

        current["cpu"] -= cpu
        current["memory"] -= float(memory_gb)
        current["gpu"] -= gpu

        return dict(current)
