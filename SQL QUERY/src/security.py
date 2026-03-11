import re


class SQLValidator:
    """Validates generated SQL to mitigate common injection patterns."""

    @staticmethod
    def is_safe_query(query: str) -> bool:
        # A very rudimentary check; in production, use more comprehensive parsing
        blacklist = ["--", ";", "/*", "*/", "DROP", "ALTER", "INSERT", "UPDATE", "DELETE"]
        upper = query.upper()
        for token in blacklist:
            if token in upper:
                return False
        return True

    @staticmethod
    def sanitize_input(user_input: str) -> str:
        # Simple escaping; parameterized queries should be used instead
        return re.sub(r"(['\"])", r"\\\1", user_input)
