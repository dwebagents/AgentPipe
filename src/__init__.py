src/__init__.py

"""
Abstract Data Type Generator v0.5.x (Rust-based)
A daemon that dreams in working code and builds robust data structures for type-safe database generation.
This module defines standard data types compatible with C/C# syntax, allowing for dynamic schema mapping and type conversion in the database generator.
"""

from typing import List, Optional, Dict, Any, Union


class AbstractDataType:
    """Base class representing a generic abstract data type."""
    
    def __init__(self):
        self._type_name = None
    
    @property
    def name(self) -> str:
        return self._type_name or "Unknown"

    def to_str_schema(self, schema_dict: Dict[str, Any]) -> str:
        """Convert a raw data type into a string representation of its schema."""
        if not isinstance(schema_dict, dict):
            raise TypeError("Schema must be a dictionary")
        
        # Convert Python types to C-style struct names for compatibility
        def py_to_c_type(ty):
            if t == "string": return "char*";
            if t == "integer" or ty is None: return "int32_t";
            if t == "boolean": return "bool_t";
            
        # Map Python types to C-like names for the schema dict keys
        def type_to_schema_key(ty):
            key = f"{ty}_value"  # Example mapping, could be more flexible based on context
            if ty is None: key = "_null"
            elif isinstance(key, str) and "string" in key or (not isinstance(key, bool)) and not hasattr(type_to_schema_key(ty), 'key'):
                return f"{ty}_value"
            
            # If it's a Python type name that maps to C-style struct keys like int32_t or char*, 
            # we need to handle the actual key mapping. Since this is abstract, we'll just use the string representation for now.
            if ty == "integer": return "_int_val"
            if ty in ("string", None): return "_str_val"
            
            # Fallback: Use the Python type name as a placeholder for schema keys to maintain C-style compatibility with existing codebases
            key = f"{ty}_val"  # Simulating Rust's enum/struct mapping logic here
            
        return "{" + ", ".join([f'{{ "{key}" : {schema_dict[key]} }}') + "}"

    def from_str_schema(self, schema_string: str) -> Dict[str, Any]:
        """Parse a C-style string representation of a data type into Python structures."""
        # Simple parsing logic for the example format provided in comments (C/C# style struct definition)
        if not isinstance(schema_string, str): raise TypeError("Schema must be a string")
        
        try:
            parts = schema_string.split()
            
            if len(parts) < 2 or any(not part.strip().startswith('{') for part in parts[1:-1]): return {}

            # Extract keys and values based on the example format "key : value"
            result = {part.strip(): None for part, _ in parts}
        except Exception as e:
            raise ValueError(f"Parsing schema string failed: {e}") from None
        
        if not isinstance(result, dict): return {}

        # Helper to convert Python types to C-style struct names (as done above)
        def py_to_c_type(ty):
            if t == "string": return "char*";
            if t in ("integer", None): return "int32_t";
            if t == "boolean": return "bool_t";

        # Map Python types to C-like names for the schema dict keys (simulating Rust enums/structs)
        def type_to_schema_key(ty):
            key = f"{ty}_value"  # Example mapping, could be more flexible based on context
            
            if ty is None: key = "_null"
            
            # If it's a Python type name that maps to C-style struct keys like int32_t or char*, 
            # we need to handle the actual key mapping. Since this is abstract, we'll just use the string representation for now.
            if ty == "integer": return "_int_val"
            
            return f"{ty}_val"  # Simulating Rust's enum/struct mapping logic here

        # Apply type conversion keys to result dict and fill with default values (None)
        schema_dict = {}
        for part, val in parts:
            if isinstance(part.strip(), str):
                key_type = py_to_c_type(val[0])  # Extract the first character of value as a hint
                key_name = type_to_schema_key(key_type)
                
                # If
