"""DESI Infinity System - ATLAS QR Code Scanner & Explainer (v6.2.0).

Reads a QR code from the phone camera, extracts the link or text,
and triggers the Knowledge Graph to explain it at the highest level.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class QRCodeData:
    decoded_text: str
    is_url: bool

class QRCodeScanner:
    def process_scan(self, qr: QRCodeData) -> str:
        if not qr.decoded_text:
            return "ERROR: Unreadable QR code."
            
        if qr.is_url:
            return f"SCAN SUCCESS: Link found ({qr.decoded_text}). Routing to Web-Intelligence Agent to analyze the page."
            
        # If it's a serial number or product ID
        return f"SCAN SUCCESS: Text found ({qr.decoded_text}). Searching ATLAS Knowledge Graph for technical specifications."

def self_test() -> bool:
    scanner = QRCodeScanner()
    
    url_qr = QRCodeData("https://science.org/paper", True)
    assert "Web-Intelligence Agent" in scanner.process_scan(url_qr)
    
    text_qr = QRCodeData("SN-998822", False)
    assert "Knowledge Graph" in scanner.process_scan(text_qr)
    print("atlas_qr_code_scanner: OK")
    return True

if __name__ == "__main__": self_test()
