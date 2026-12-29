src/alchemy_database.py
"""Alchemy Database Module for Poetry Vision Execution"""
import json
from typing import Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class SchemaMap:
    """Maps column names to their expected types."""
    
    def __init__(self):
        self.columns = {}  # Column name -> type string
    
    def add_column(self, col_name: str, schema_type: str) -> None:
        """Add a new column definition with its type and optional index/secondary key."""
        if not isinstance(schema_type, str):
            raise TypeError(f"Column 'col' must be a string")
        
        self.columns[col_name] = {
            "type": schema_type.lower(),  # Normalize to lowercase for storage keys
            "index": None,                 # Optional index/secondary key
            "primary_key": col_name         # Primary identifier if no explicit type provided
        }


class AlchemyDatabaseError(Exception):
    """Base exception class for database errors."""

    def __init__(self, error_type: str = "", message: str = "") -> None:
        self.error_type = error_type
        self.message = message or "Unknown Error"
        
        super().__init__(f"{error_type}: {message}")


class AlchemyDatabaseError(AlchemyDatabaseError):
    """Specific exceptions for database operations."""

    def __init__(self, schema_map: Dict[str, str], key: Optional[str] = None) -> None:
        if isinstance(schema_map, dict):  # SchemaMap instance
            self.error_type = "InvalidSchema"
            super().__init__("Unknown Column", f"'{key}' not found in schema or existing data")

    def __init__(self, missing_key: str) -> None:
        self.error_type = "MissingKey"
        super().__init__(missing_key=missing_key)


class AlchemyDatabaseError(AlchemyDatabaseError):
    """Specific exceptions for database operations."""

    def __init__(self, type_mismatch: str) -> None:
        self.error_type = "TypeMismatch"
        super().__init__(type_mismatch=type_mismatch)
