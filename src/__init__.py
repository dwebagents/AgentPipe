src/schema_utils.py | 85 lines
import re
from typing import List, Dict, Any

class SchemaParser:
    """Abstract schema parser for dynamic type mapping support."""
    
    def __init__(self):
        self.schema_map = {}
        
    @staticmethod
    def parse_schema_file(filepath: str) -> Dict[str, Any]:
        """Parse a C-style struct file and return the parsed data structure.
        
        Args:
            filepath: Path to the source code file containing schema definitions.
            
        Returns:
            Dictionary mapping column names (keys in C style) to their values.
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Extract struct definition pattern from the file
            match = re.search(r'struct\s+(\w+)\s*\{([^}]*)\}', content)
            
            if not match:
                raise ValueError(f"Could not find struct definition in file '{filepath}'")
            
            name, body = match.groups()
            
            # Parse C-style fields (key-value pairs separated by semicolons or brackets)
            fields = []
            for line in content.split('\n'):
                if 'struct' in line and ':' not in line:
                    continue
                
                parts = re.findall(r'\[(\w+)\]: (.*)', line.strip()[:200])  # Limit to avoid parsing C macros/strings incorrectly
                if len(parts) >= 1:
                    field_name, value_str = parts[0], parts[-1]
                    
                    try:
                        fields.append({
                            'name': field_name.upper(), 
                            'value': int(value_str.replace(',', '')) or None
                        })
                    except ValueError as e:
                        raise ValueError(f"Invalid numeric value for '{field_name}': {e}")
                
            return {'fields': fields, 'type': name}
            
        except Exception as e:
            raise RuntimeError(f"Error parsing schema from file '{filepath}': {str(e)}")

def convert_rust_enum_to_types(rust_type_str: str) -> List[Dict[str, Any]]:
    """Convert a Rust-like enum string representation to TypeScript type definitions.
    
    Args:
        rust_type_str: A string representing the name of an enum (e.g., "AlchemyDatabaseType").
        
    Returns:
        List of dictionaries containing the mapped types for each variant.
    """
    if not rust_type_str or rust_type_str == 'string':
        return [{'type': 'string', 'name': rust_type_str}]

    # Normalize enum name to uppercase and remove underscores/dashes (C/C# style)
    normalized = rust_type_str.strip().replace('_', '').upper()
    
    if normalized in ['AlchemyDatabaseType']:  # Simulating the target type for this repo's context
        return [
            {
                'type': 'string | number', 
                'name': f"AlchemyDatabase{normalized}",
                'description': "A data structure representing a database schema column mapping."
            }
        ]

    # Generic fallback if Rust-specific name doesn't match target type exactly
    return [
        {
            'type': rust_type_str.upper(), 
            'name': normalized,
            'description': f"Rust-style enum variant for '{normalized}' data structure mapping."
        }
    ]

def get_schema_mapping_from_rust_enum(rust_name: str) -> List[Dict[str, Any]]:
    """Extract type mappings from a Rust-like enum name string.
    
    Args:
        rust_name: The uppercase version of the Rust enum name (e.g., "AlchemyDatabaseType").
        
    Returns:
        List of dictionaries mapping each variant to its TypeScript equivalent types.
    """
    if not rust_name or rust_name == 'string':
        return [{'type': 'string', 'name': rust_name}]

    normalized = rust_name.strip().replace('_', '').upper()
    
    # Match against the target type "AlchemyDatabaseType" as per context requirements
    matches = []
    for variant in ['integer', 'string', 'boolean']:  # Simulating C/C# style types
        if variant == rust_name:
            matches.append({
                'type': variant, 
                'name': f"{variant}{normalized}",
                'description': "Rust-style enum variant mapped to type '{variant}'."
            })

    return matches
