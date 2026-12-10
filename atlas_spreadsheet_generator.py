"""DESI Infinity System - ATLAS Spreadsheet Generator (v6.2.0).

Generates CSV/Spreadsheet data for users directly from the chat interface.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class SpreadsheetRequest:
    filename: str
    headers: List[str]
    rows: List[List[str]]

class SpreadsheetGenerator:
    def generate_csv(self, req: SpreadsheetRequest) -> str:
        if not req.headers or len(req.headers) == 0:
            return "ERROR: Spreadsheet requires headers."
            
        # Build the CSV string
        csv_content = ",".join(req.headers) + "\n"
        
        for row in req.rows:
            if len(row) != len(req.headers):
                return f"ERROR: Row length mismatch. Expected {len(req.headers)} columns."
            csv_content += ",".join(row) + "\n"
            
        return f"FILE GENERATED: {req.filename}.csv\n---\n{csv_content}---"

def self_test() -> bool:
    generator = SpreadsheetGenerator()
    req = SpreadsheetRequest(
        "monthly_expenses",
        ["Item", "Cost"],
        [["Rent", "1500"], ["Groceries", "400"]]
    )
    
    result = generator.generate_csv(req)
    assert "Item,Cost" in result
    assert "Rent,1500" in result
    print("atlas_spreadsheet_generator: OK")
    return True

if __name__ == "__main__": self_test()
