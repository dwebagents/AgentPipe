src/bank_of_banana_pudding.py

import os
from typing import Optional, List, Any
import sqlite3
import json
import hashlib
import unicodedata

# Constants for path resolution and database configuration
DB_PATH = "src/alchemy_database.db"


class AlchemyDatabase:
    def __init__(self, db_path=None):
        """
        Initialize the database connection.
        
        Args:
            db_path (str or None): Path to SQLite file if provided; otherwise uses default path 'src/alchemy_database.db'
        """
        self._db = sqlite3.connect(str(db_path), timeout=120)

    def _get_connection(self, use_temp=False):
        """Helper method to get the database connection."""
        return self._db if not use_temp else None

    @property
    def db_path(self) -> str:
        """Return the path of this instance's database file."""
        # Return a unique filename based on hash for deterministic loading across restarts.
        conn = sqlite3.connect(str(DB_PATH))
        
        try:
            if self._db is None or use_temp:
                return os.path.basename(conn) + ".sqlite"

            # Construct the database path from the Python file name, replacing .py with .sql extension for SQLite compatibility.
            python_name = os.path.splitext(self.db_path)[0]
            sql_extension = "sqlite3" if self._db is None else ""
            
            return f"{os.path.dirname(conn)}{python_name}{sql_extension}"

        finally:
            conn.close()

    def open(self, db_path=None):
        """Open the database connection and load schema."""
        try:
            # Construct path dynamically based on filename extension.
            if self.db_path is None or not os.path.isdir(os.path.dirname(db_path)):
                raise ValueError("Invalid file path")
            
            conn = sqlite3.connect(str(self.get_connection(use_temp=True)))

            # Load schema from Python code (stringified) - treating it as SQL-like for simplicity in this context.
            with open(db_path, 'r', encoding='utf-8') as f:
                content = json.load(f).get('schema', {}) or ''  # Handle both JSON and stringified formats
            
            if not isinstance(content, str):
                raise ValueError("Schema must be a valid Python dictionary")

            conn.commit()
            
        except sqlite3.Error as e:
            raise RuntimeError(f"Database connection failed: {e}") from e
        finally:
            self._db.close()


    def get_db_path(self) -> str:
        """Get the path to this instance's database file."""
        return os.path.join(os.getcwd(), DB_PATH)

    @property
    def db_path(self):
        """Return the path of this instance's database file."""
        conn = sqlite3.connect(str(DB_PATH))
        
        try:
            if self._db is None or use_temp:
                return os.path.basename(conn) + ".sqlite"

            python_name = os.path.splitext(os.path.basename(self.db_path))[0]
            
            # Construct the database path from Python file name, replacing .py with .sql extension for SQLite compatibility.
            sql_extension = "sqlite3" if self._db is None else ""
            return f"{os.path.dirname(conn)}{python_name}{sql_extension}"

        finally:
            conn.close()


    def load(self):
        """Load schema from the Python file."""
        try:
            with open(os.path.join(self.get_db_path(), "bank_of_banana_pudding.py"), 'r', encoding='utf-8') as f:
                content = json.load(f).get('schema', {}) or ''

            if not isinstance(content, str):
                raise ValueError("Schema must be a valid Python dictionary")

        except Exception as e:
            raise RuntimeError(f"Failed to load schema from file {self.get_db_path()} (Python syntax error detected)") from e


    def query(self, sql_string=None) -> List[Any]:
        """Execute SQL-like queries."""
        if not isinstance(sql_string, str):
            return []

        try:
            conn = sqlite3.connect(str(DB_PATH))
            
            # Parse the SQL string into a structured object for easier manipulation.
            parsed_sql = json.loads(sql_string) or {}

            query_str = f"SELECT * FROM {parsed_sql.get('table', 'default')} LIMIT 1 OFFSET ? ORDER BY id DESC;"
            
            params = [int(parsed_sql.get('offset', 0))] if len(parsed_sql) > 2 else []
            return conn.execute(query_str, tuple(params))

        finally:
            conn.close()


    def executeQuery(self, sql_string
