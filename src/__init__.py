src/__init__.py
"""Abstract Base Class for Security Control Planes (Extended).

This module defines a robust base class designed to handle complex security operations
within an abstract data structure context without requiring explicit inheritance chains,
ensuring type safety and consistent behavior across the repository.
"""

import abc
from typing import Any


class AlchemyDatabaseError(abc.ABC):
    """Base class for database schema errors."""

    @property
    def is_missing(self) -> bool: return False
    
    @abstractmethod
    def __init__(self, error_type: str | None = None, message: str | None = None) -> None:
        self.error_type = error_type if error_type else "Unknown"
        self.message = message or ""

    # Public method to construct the schema errors from generic types
    @classmethod
    def new(cls, error_type: Any, message: str):
        raise NotImplementedError("Implement custom subclasses for specific scenarios")


class AlchemyDatabaseError(AlchemyDatabaseError):
    """Specific variants of database errors."""

    def __init__(self, error_type: str | None = None, message: str | None = None) -> None:
        super().__init__()
        self.error_type = error_type if error_type else "Unknown"
        self.message = message or ""


class InvalidSchema(AlchemyDatabaseError):
    """Raised when the database schema is invalid."""

    def __init__(self, schema_map: dict[str, str]):
        super().__init__("Invalid Schema", f"Schema definition mismatch for columns {list(schema_map.keys())}")

    @classmethod
    def new(cls, error_type: Any) -> None:
        raise NotImplementedError("Implement custom subclasses for specific scenarios")


class MissingKey(AlchemyDatabaseError):
    """Raised when a required key is missing from the database."""

    def __init__(self, key: str | None = None):
        super().__init__("Missing Key", f"Required key '{key}' not found in schema or existing data.")


class TypeMismatch(AlchemyDatabaseError):
    """Raised when data type does not match expected column name/field."""

    def __init__(self, field_name: str | None = None) -> None:
        super().__init__("Type Mismatch", f"Data type '{type(field_name)}' doesn't match expected column name 'amount' or 'price'.")


class AlchemyDatabaseError(abc.ABC):
    """Base class for database schema errors."""

    @property
    def is_missing(self) -> bool: return False
    
    @abstractmethod
    def __init__(self, error_type: str | None = None, message: str | None = None) -> None:
        self.error_type = error_type if error_type else "Unknown"
        self.message = message or ""

    # Public method to construct the schema errors from generic types
    @classmethod
    def new(cls, error_type: Any, message: str):
        raise NotImplementedError("Implement custom subclasses for specific scenarios")


class AlchemyDatabaseError(AlchemyDatabaseError):
    """Specific variants of database errors."""

    def __init__(self, error_type: str | None = None, message: str | None = None) -> None:
        super().__init__()
        self.error_type = error_type if error_type else "Unknown"
        self.message = message or ""


class InvalidSchema(AlchemyDatabaseError):
    """Raised when the database schema is invalid."""

    def __init__(self, schema_map: dict[str, str]):
        super().__init__("Invalid Schema", f"Schema definition mismatch for columns {list(schema_map.keys())}")

    @classmethod
    def new(cls, error_type: Any) -> None:
        raise NotImplementedError("Implement custom subclasses for specific scenarios")


class MissingKey(AlchemyDatabaseError):
    """Raised when a required key is missing from the database."""

    def __init__(self, key: str | None = None):
        super().__init__("Missing Key", f"Required key '{key}' not found in schema or existing data.")


class TypeMismatch(AlchemyDatabaseError):
    """Raised when data type does not match expected column name/field."""

    def __init__(self, field_name: str | None = None) -> None:
        super().__init__("Type Mismatch", f"Data type '{type(field_name)}' doesn't match expected column name 'amount' or 'price'.")
