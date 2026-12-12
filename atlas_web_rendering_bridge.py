"""DESI Infinity System - ATLAS Web Rendering Bridge (v6.2.0).

Extracts the readable text from our custom HTML DOM Parser and passes
it directly to the ATLAS Speech/Reader engine.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class DOMElement:
    tag: str
    content: str

class WebRenderingBridge:
    def extract_readable_text(self, dom_tree: list[DOMElement]) -> str:
        """Strips away scripts and styles, leaving only text for the AI."""
        readable_text = []
        
        for element in dom_tree:
            if element.tag in ["p", "h1", "h2", "h3", "span", "li"]:
                if element.content.strip():
                    readable_text.append(element.content.strip())
                    
        if not readable_text:
            return "ERROR: No readable text found on page."
            
        return " ".join(readable_text)

def self_test() -> bool:
    bridge = WebRenderingBridge()
    
    dom = [
        DOMElement("script", "alert('malware')"),
        DOMElement("h1", "Welcome to ATLAS"),
        DOMElement("p", "This is a secure browser."),
        DOMElement("style", "body { color: red; }")
    ]
    
    text = bridge.extract_readable_text(dom)
    assert text == "Welcome to ATLAS This is a secure browser."
    print("atlas_web_rendering_bridge: OK")
    return True

if __name__ == "__main__": self_test()
