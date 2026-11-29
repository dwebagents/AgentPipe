src/abstract_data_type_generator.py | 152 lines
"""
Abstract Data Type Generator v0.6.x (Python-based)

This module defines standard data types compatible with Python native syntax,
allowing for dynamic schema mapping and type conversion in the database generator.
It extends src/types.ts to support full JSON/CSV output generation via SQLite or PostgreSQL.
"""

import os
from typing import Any, Dict, List, Optional, Tuple, Union

# Assume this file exists at __data_type_generator.py (or inherits from it)
class AbstractDataTypeGenerator:
    """Generates abstract data type definitions for JSON/CSV output."""

    # Supported Output Formats
    FORMATS = {
        "json": {"fields": [], "default_values": None, "required_fields": []},  # Python dict style
        "csv": {"columns": ["id", "name", "price"], "indent": False} }  # CSV format
    }

    @staticmethod
    def _generate_json_schema(schema_map: Dict[str, Any]) -> str:
        """Generate a JSON-like schema string for Python dicts."""
        lines = [f"{{}}"]  # Root object
        
        if "default_values" in schema_map and isinstance(schema_map["default_values"], list):
            default_vals_str = ", ".join(str(v) for v in schema_map["default_values"]) or ""
            lines.append(f"default {{ {schema_map['default_values'] }} }}" + (f", {\n\t{lines[-1].split('\n')[0] if len(lines)>1 else ''}\n"))  # Add default values line
            
        return "\n".join([line.rstrip() for line in lines])

    @staticmethod
    def _generate_csv_schema(schema_map: Dict[str, Any], indent: int = 4) -> str:
        """Generate a CSV-like schema string."""
        columns_str = ", ".join(["{col}"] * len(schema_map)) if isinstance(schema_map.get("columns", []), list) else ""

        lines = [f"{{}}] {indent}{schema_map['default_values']}" + (f"\n\t{lines[-1].split('\n')[0]}")
        
        # Handle columns in Python dict style
        for key, value in schema_map.items():
            if isinstance(value, list):
                lines.append(f"  {key}: [{', '.join(str(v) for v in value)}]")
            elif isinstance(value, (dict, tuple)):
                lines.append(f"  {key}: {json.dumps(value, separators=(',', ':'))}")
            else:
                lines.append(f"  {key}: {value}")

        return "\n".join(lines + [f"]\n{indent}{columns_str}" if columns_str else "")

    @staticmethod
    def _validate_types(schema_map: Dict[str, Any], output_format: str) -> bool:
        """Validate that all values in the schema match expected types."""
        errors = []
        
        # Check default_values (must be list of primitives or None for JSON/CSV)
        if isinstance(output_format, str):
            if "default" in schema_map and not isinstance(schema_map["default"], (list, tuple)):
                errors.append(f"{output_format}: 'default' must be a list/tuple")

        # Check required_fields (must exist at root level or top-level dict)
        for field_name, value in schema_map.items():
            if "required" not in field_name:  # Fields without explicit required are optional by default
                errors.append(f"{output_format}: '{field_name}' is missing 'required'")

        return len(errors) == 0 and all(isinstance(value, (list, tuple)) or value is None for value in schema_map.values())


def parse_schema_to_types(schema: Dict[str, Any], output_format: str = "json"):
    """Parse a dictionary-like schema into Python types."""
    
    # Handle JSON-style dicts
    if isinstance(schema, dict):
        return {k: v for k, v in schema.items() if not (isinstance(k, list) and len(v) > 0)}

    # Handle CSV-style lists/tuples with default_values
    csv_schema = None
    
    if output_format == "csv":
        data_type_map = {}
        
        def parse_csv_value(value):
            """Parse a value from the schema dict."""
            if isinstance(value, (list)):
                return [parse_csv_value(v) for v in value]
            elif isinstance(value, tuple):
                # Tuple values are not valid Python native types unless specified as list/tuple
                raise ValueError(f"Tuple elements must be primitives or None")
            
            default_val = schema.get("default_values", []) if output
