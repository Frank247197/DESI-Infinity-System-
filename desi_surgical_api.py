"""DESI Infinity System - DESI Surgical API (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class APIResponse:
    status_code: int
    data: dict

    def is_successful(self) -> str:
        if 200 <= self.status_code < 300:
            return f"SUCCESS: {self.data}"
        return f"ERROR: Status {self.status_code}"

def self_test() -> bool:
    assert "SUCCESS" in APIResponse(200, {"status": "ok"}).is_successful()
    assert "ERROR" in APIResponse(500, {}).is_successful()
    print("desi_surgical_api: OK")
    return True

if __name__ == "__main__": self_test()
