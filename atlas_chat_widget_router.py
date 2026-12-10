"""DESI Infinity System - ATLAS Chat Widget Router (v6.2.0).

The 'Child Port' that allows the user to switch ATLAS from a heavy 3D 
avatar mode into a fast, text-only chat box for quick drafting.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class InterfaceMode:
    mode_type: str # "3d_avatar", "chat_widget", "voice_only"

class ChatWidgetRouter:
    def switch_mode(self, current_mode: InterfaceMode, requested_mode: str) -> str:
        valid_modes = ["3d_avatar", "chat_widget", "voice_only"]
        
        if requested_mode not in valid_modes:
            return "ERROR: Interface mode not found."
            
        if current_mode.mode_type == "3d_avatar" and requested_mode == "chat_widget":
            return "SWITCHING: Disabling 3D renderer. Loading lightweight text box. Ready for fast typing."
            
        if current_mode.mode_type == "chat_widget" and requested_mode == "3d_avatar":
            return "SWITCHING: Loading 3D anatomy models and professor avatars. Ready for live teaching."
            
        return f"ACTIVE: Interface is already in {requested_mode} mode."

def self_test() -> bool:
    router = ChatWidgetRouter()
    current = InterfaceMode("3d_avatar")
    
    assert "lightweight text box" in router.switch_mode(current, "chat_widget")
    assert "ERROR" in router.switch_mode(current, "hologram")
    print("atlas_chat_widget_router: OK")
    return True

if __name__ == "__main__": self_test()
