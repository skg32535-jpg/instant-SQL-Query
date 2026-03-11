import sqlite3
from typing import Any, List, Tuple


class DatabaseManager:
    """Handles SQLite database connections and schema introspection."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row

    def close(self) -> None:
        self.conn.close()

    def execute(self, query: str, params: Tuple = ()) -> List[sqlite3.Row]:
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        cursor.close()
        return results

    def get_tables(self) -> List[str]:
        """Return a list of table names in the database."""
        rows = self.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';"
        )
        return [row[0] for row in rows]

    def get_columns(self, table: str) -> List[str]:
        """Return a list of column names for a given table."""
        rows = self.execute(f"PRAGMA table_info({table});")
        return [row['name'] for row in rows]
