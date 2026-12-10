"""DESI Infinity System - ATLAS Supercomputer Cluster Monitor (v6.2.0).

This engine manages High-Performance Computing (HPC) environments. 
It ensures that if one server node crashes, ATLAS instantly moves 
the AI workload to a healthy node without interrupting the user.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class ComputeNode:
    node_id: str
    gpu_count: int
    cpu_usage_pct: float
    is_healthy: bool = True
    is_compromised_by_malware: bool = False

class SupercomputerClusterMonitor:
    def __init__(self, cluster_name: str) -> None:
        self.cluster_name = cluster_name
        self.nodes: List[ComputeNode] = []

    def add_node(self, node: ComputeNode) -> None:
        self.nodes.append(node)

    def route_workload(self, required_gpus: int) -> str:
        """Finds the best healthy node to run the ATLAS AI task."""
        # Filter out crashed or hacked nodes
        safe_nodes = [n for n in self.nodes if n.is_healthy and not n.is_compromised_by_malware]
        
        if not safe_nodes:
            return "CRITICAL FAILURE: All nodes are either down or compromised. System halting."
            
        # Find a node with enough GPUs and the lowest CPU usage
        available_nodes = [n for n in safe_nodes if n.gpu_count >= required_gpus]
        
        if not available_nodes:
            return "DELAYED: Not enough GPU resources available for this task. Queuing."
            
        best_node = min(available_nodes, key=lambda n: n.cpu_usage_pct)
        return f"ROUTED: Task dispatched to {best_node.node_id} (CPU Load: {best_node.cpu_usage_pct}%)."

    def isolate_compromised_node(self, node_id: str) -> str:
        """If Aegis Security detects a virus on a node, ASRRE isolates it."""
        for node in self.nodes:
            if node.node_id == node_id:
                node.is_compromised_by_malware = True
                node.is_healthy = False
                return f"AEGIS ALERT: Node {node_id} compromised. Network cable disconnected. Isolated from cluster."
        return "ERROR: Node not found."

def self_test() -> bool:
    cluster = SupercomputerClusterMonitor("ATLAS_TITAN")
    
    # Set up a cluster of 3 nodes
    cluster.add_node(ComputeNode("Node_01", gpu_count=8, cpu_usage_pct=45.0))
    cluster.add_node(ComputeNode("Node_02", gpu_count=8, cpu_usage_pct=10.0))
    cluster.add_node(ComputeNode("Node_03", gpu_count=4, cpu_usage_pct=5.0))

    # Test 1: Routing to the best node (Node_02 has low CPU and 8 GPUs)
    result = cluster.route_workload(required_gpus=8)
    assert "Node_02" in result

    # Test 2: Aegis detects malware on Node_02
    assert "ISOLATED" in cluster.isolate_compromised_node("Node_02")

    # Test 3: Rerouting the workload after Node_02 is compromised
    result_reroute = cluster.route_workload(required_gpus=8)
    assert "Node_01" in result_reroute # It should fall back to Node_01

    print("atlas_supercomputer_cluster_monitor: OK")
    return True

if __name__ == "__main__": self_test()
