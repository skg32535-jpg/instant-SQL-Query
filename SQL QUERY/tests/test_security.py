from src.security import SQLValidator


def test_safe_query():
    assert SQLValidator.is_safe_query("SELECT * FROM users")
    assert not SQLValidator.is_safe_query("DROP TABLE users;")


def test_sanitize_input():
    raw = "O'Reilly"
    sanitized = SQLValidator.sanitize_input(raw)
    assert sanitized == "O\\'Reilly"
