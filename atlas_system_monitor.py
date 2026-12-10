"""DESI Infinity System - ATLAS System Monitor (v6.2.0).

Implements Section 3 & 4 of ASRRE. Continuously monitors internal modules
and external API connections for health and latency.
"""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class ModuleHealth:
    module_name: str
    is_responding: bool
    latency_ms: float
    memory_usage_mb: float

class SystemMonitor:
    def __init__(self, latency_threshold_ms: float = 200.0) -> None:
        self.latency_threshold = latency_threshold_ms

    def check_health(self, health: ModuleHealth) -> str:
        if not health.is_responding:
            return f"CRITICAL: Module '{health.module_name}' is unresponsive. Triggering recovery."
        
        if health.latency_ms > self.latency_threshold:
            return f"WARNING: Module '{health.module_name}' latency high ({health.latency_ms}ms)."
            
        if health.memory_usage_mb > 4096.0: # 4GB limit
            return f"WARNING: Module '{health.module_name}' memory usage critical."
            
        return "HEALTHY: Module operating normally."

def self_test() -> bool:
    monitor = SystemMonitor(latency_threshold_ms=100.0)
    
    crashed = ModuleHealth("database_connector", is_responding=False, latency_ms=0, memory_usage_mb=0)
    assert "CRITICAL" in monitor.check_health(crashed)
    
    slow = ModuleHealth("ai_reasoner", is_responding=True, latency_ms=150.0, memory_usage_mb=1024.0)
    assert "WARNING" in monitor.check_health(slow)
    
    good = ModuleHealth("api_gateway", is_responding=True, latency_ms=20.0, memory_usage_mb=512.0)
    assert "HEALTHY" in monitor.check_health(good)
    
    print("atlas_system_monitor: OK")
    return True

if __name__ == "__main__": self_test()
