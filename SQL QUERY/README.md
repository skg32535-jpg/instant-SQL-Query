# SQL Query Generator

An AI-powered natural language to SQL assistant built in Python using SQLite. The system leverages IBM Granite 3.3 2B Instruct model to convert plain English requests into secure, production-ready SQL queries. It intelligently detects tables and columns, generates conditions, applies security validation, and provides exportable query outputs through an interactive interface (likely a web UI or CLI).

## Features

- Natural language to SQL conversion
- Security validation to prevent SQL injection
- Supports SQLite databases
- Interactive interface via Flask web app
- Modular architecture for AI, DB, and security components

## Getting Started

1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python src/main.py
   ```

## Project Structure

```
src/
  main.py
  ai_handler.py
  db_utils.py
  security.py

tests/
  test_db_utils.py
  test_security.py

requirements.txt
README.md
```

## Notes

- Replace the AI handler with actual calls to IBM Granite 3.3 2B Instruct via relevant SDK or API.
- Ensure database schema discovery logic is implemented.
