"""DESI Infinity System - ATLAS Load Balancer Router (v6.2.0).

Distributes traffic across multiple servers so ATLAS doesn't crash.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class ServerNode:
    node_id: str
    ip_address: str
    current_load: int = 0
    max_capacity: int = 1000

class LoadBalancer:
    def __init__(self, nodes: List[ServerNode]) -> None:
        if not nodes:
            raise ValueError("Load balancer requires at least one node.")
        self.nodes = nodes

    def route_request(self) -> str:
        # Find the node with the lowest current load
        target_node = min(self.nodes, key=lambda n: n.current_load)
        
        if target_node.current_load >= target_node.max_capacity:
            return "503 SERVICE UNAVAILABLE: All servers at maximum capacity."
            
        target_node.current_load += 1
        return f"ROUTED: Request sent to Node {target_node.node_id} ({target_node.ip_address}). Load: {target_node.current_load}/{target_node.max_capacity}"

def self_test() -> bool:
    nodes = [
        ServerNode("N1", "192.168.1.10", current_load=800),
        ServerNode("N2", "192.168.1.11", current_load=200),
        ServerNode("N3", "192.168.1.12", current_load=500)
    ]
    lb = LoadBalancer(nodes)
    
    # N2 has the lowest load, so it should get the request
    result = lb.route_request()
    assert "Node N2" in result
    assert nodes[1].current_load == 201
    
    print("load_balancer_router: OK")
    return True

if __name__ == "__main__": self_test()
