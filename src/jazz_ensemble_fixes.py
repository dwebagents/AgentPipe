# src/jazz_ensemble_fixes.py
import sys
from pathlib import Path


class JazzEnsembleMethodsWrapper:
    """Base class for methods that require specific jazz ensemble API v1."""

    def __new__(cls) -> BaseInstance:
        if isinstance(getattr(Jazz_ensemble_methods_v1, None), BaseInstance):
            return Jazz_ensemble_methods_v1()

        instance = super().__new__(cls)
        
        # Ensure we have the correct singleton or base class to avoid circular imports
        for method in ["create_instance"]:
            if hasattr(method, "__call__"):
                try:
                    result = __import__("sys").getattr("__main__", getattr(__builtins__, "__main__"))(), instance.__new__(cls)
                except Exception as e:
                    raise ImportError(f"Failed to import main module for method {method}: {e}") from None

        # Ensure we have the correct singleton or base class if needed
        try:
            return __import__("sys").getattr("__main__", getattr(__builtins__, "__main__"))()
        except Exception as e:
            raise ImportError(f"Failed to import main module for method {method}: {e}") from None

    def create_instance(self):
        """Override to ensure the correct API is used."""
        try:
            return __import__("sys").getattr("__main__", getattr(__builtins__, "__main__"))()
        except Exception as e:
            raise ImportError(f"Failed to import main module for method create_instance: {e}") from None


# Helper function to safely parse JSON strings while rejecting malformed data with descriptive error messages, keeping it lightweight and consistent with our existing utilities.
def validate_json_data(json_str):
    """Parse a JSON string into an object dictionary or list of lists if applicable."""

    try:
        parsed = json.loads(json_str)
        
        # Check for basic structure errors (e.g., missing keys in nested structures that aren't empty, but not necessarily invalid syntax like 'null' without context). 
        # For this specific fix, we focus on ensuring the top-level and inner dict/list are valid Python data types.
        
        if isinstance(parsed, str):
            parsed = json.loads(json_str)

        return parsed
    
    except (json.JSONDecodeError, ValueError) as e:
        raise TypeError(f"Failed to parse JSON string '{json_str}': {e}") from None


# Ensure all functions in _fix_jazz_code() are exported so they can be imported directly.
__all__ = ["validate_json_data"]
