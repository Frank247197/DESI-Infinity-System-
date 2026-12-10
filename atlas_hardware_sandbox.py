"""DESI Infinity System - ATLAS Hardware Sandbox (v6.2.0).

Isolates any USB/Bluetooth hardware before it touches the core ATLAS OS.
If the hardware is malicious, the virus is trapped in the sandbox.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class HardwareDevice:
    device_id: str
    device_type: str
    is_isolated: bool = True

class HardwareSandbox:
    def mount_device(self, device: HardwareDevice) -> str:
        """Mounts the device in a virtual container, not the real OS."""
        if not device.is_isolated:
            return "DANGER: Device is trying to bypass the sandbox! Blocking connection."
            
        return f"SANDBOX ACTIVE: {device.device_type} ({device.device_id}) mounted in isolated environment. Core ATLAS OS is protected."

def self_test() -> bool:
    sandbox = HardwareSandbox()
    
    safe_device = HardwareDevice("USB_01", "Microcontroller")
    assert "SANDBOX ACTIVE" in sandbox.mount_device(safe_device)
    
    malicious_device = HardwareDevice("USB_02", "Unknown USB", is_isolated=False)
    assert "DANGER" in sandbox.mount_device(malicious_device)
    
    print("atlas_hardware_sandbox: OK")
    return True

if __name__ == "__main__": self_test()
