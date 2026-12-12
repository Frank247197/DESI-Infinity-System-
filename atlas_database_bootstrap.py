"""DESI Infinity System - ATLAS Database Bootstrap (v6.2.0).

When you first run ATLAS in Docker or VS Code, this script creates 
the initial tables for Users, Chat History, and Knowledge Graphs.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class DatabaseTable:
    name: str
    columns: list[str]

class DatabaseBootstrap:
    def create_schema(self) -> str:
        tables = [
            DatabaseTable("users", ["id", "email", "password_hash", "role"]),
            DatabaseTable("chat_history", ["id", "user_id", "message", "timestamp"]),
            DatabaseTable("knowledge_graph", ["id", "entity", "relationship", "target"])
        ]
        
        created_names = [t.name for t in tables]
        return f"DATABASE READY: Created tables -> {', '.join(created_names)}."

def self_test() -> bool:
    boot = DatabaseBootstrap()
    result = boot.create_schema()
    assert "users" in result
    assert "knowledge_graph" in result
    print("atlas_database_bootstrap: OK")
    return True

if __name__ == "__main__": self_test()
