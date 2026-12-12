"""ATLAS UKRC - Database Manager (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

class DatabaseManager:
    def __init__(self) -> None:
        self.tables = []

    def create_migration(self, table_name: str, columns: List[str]) -> str:
        if table_name in self.tables:
            return "ERROR: Table already exists."
            
        self.tables.append(table_name)
        return f"MIGRATION CREATED: Table '{table_name}' with columns {', '.join(columns)}."

def self_test() -> bool:
    db = DatabaseManager()
    assert "MIGRATION CREATED" in db.create_migration("users", ["id", "email"])
    assert "ERROR" in db.create_migration("users", ["id", "email"])
    print("database_manager: OK")
    return True

if __name__ == "__main__": self_test()
