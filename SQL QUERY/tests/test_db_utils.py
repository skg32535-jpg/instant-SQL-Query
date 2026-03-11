import os
import sqlite3
import pytest

from src.db_utils import DatabaseManager


def setup_test_db(tmp_path):
    db_file = tmp_path / "test.db"
    conn = sqlite3.connect(db_file)
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);")
    conn.execute("INSERT INTO users (name) VALUES ('Alice'), ('Bob');")
    conn.commit()
    conn.close()
    return str(db_file)


def test_get_tables_and_columns(tmp_path):
    db_path = setup_test_db(tmp_path)
    dm = DatabaseManager(db_path)
    tables = dm.get_tables()
    assert "users" in tables
    cols = dm.get_columns("users")
    assert "id" in cols and "name" in cols
    dm.close()
