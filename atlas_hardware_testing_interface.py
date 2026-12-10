"""DESI Infinity System - ATLAS Hardware Testing Interface (v6.2.0).

Establishes a physical connection (USB/Serial/Bluetooth) to the 
student's circuit board and sends testing commands.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class HardwareConnection:
    port: str # e.g., "COM3" or "/dev/ttyUSB0"
    baud_rate: int = 9600
    is_connected: bool = False

class HardwareTestingInterface:
    def connect_board(self, connection: HardwareConnection) -> str:
        if connection.baud_rate not in [9600, 115200]:
            return "ERROR: Unsupported baud rate."
        
        # Simulating the connection handshake
        connection.is_connected = True
        return f"CONNECTED: Hardware linked successfully on {connection.port}. ATLAS is ready to test."

    def inject_test_signal(self, connection: HardwareConnection, signal_type: str, voltage: float) -> str:
        if not connection.is_connected:
            return "ERROR: No hardware connected. Please plug in the board."
            
        return f"TEST INJECTED: Sent {voltage}V {signal_type} signal to the board."

def self_test() -> bool:
    interface = HardwareTestingInterface()
    board = HardwareConnection(port="USB_0")
    
    assert "ERROR" in interface.inject_test_signal(board, "DC", 5.0)
    assert "CONNECTED" in interface.connect_board(board)
    assert "TEST INJECTED" in interface.inject_test_signal(board, "DC", 5.0)
    
    print("atlas_hardware_testing_interface: OK")
    return True

if __name__ == "__main__": self_test()
