"""DESI Infinity System - ATLAS Browser Sandbox (v6.2.0).

Since we are building the browser from scratch, we must ensure that 
malicious websites cannot access the user's local OS or ATLAS files.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class WebProcess:
    domain: str
    requested_syscall: str # e.g., "read_file", "execute_script", "network_access"

class BrowserSandbox:
    def __init__(self) -> None:
        self.allowed_syscalls = ["render_html", "fetch_image", "network_access"]

    def intercept_syscall(self, process: WebProcess) -> str:
        if process.requested_syscall not in self.allowed_syscalls:
            return f"SECURITY BLOCK: {process.domain} attempted unauthorized syscall '{process.requested_syscall}'. Process killed."
            
        return f"ALLOWED: {process.domain} executed '{process.requested_syscall}'."

def self_test() -> bool:
    sandbox = BrowserSandbox()
    
    evil_site = WebProcess("hacker.com", "read_local_passwords")
    assert "SECURITY BLOCK" in sandbox.intercept_syscall(evil_site)
    
    safe_site = WebProcess("mit.edu", "render_html")
    assert "ALLOWED" in sandbox.intercept_syscall(safe_site)
    print("atlas_browser_sandbox: OK")
    return True

if __name__ == "__main__": self_test()
