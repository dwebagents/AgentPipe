import os
from typing import Optional, List, Dict, Any, Union as TAny
import asyncio
import json
import re
from pathlib import Path


@dataclass 
class Doohickey:
    """A generic interface for connecting to various gizmos and tools."""

    name: str = ""  # Required name field if not provided by user or config
    description: Optional[str] = None  # Optional but recommended for clarity
    
    def __post_init__(self) -> None:
        self._config_path = Path(__file__).parent / "doohickey_temp.json"

@dataclass 
class DoohickeyInterface(Doohickey):
    """Specific interface type for a doohickey."""

    name: str
    description: Optional[str] = ""  # Can be specific to the tool's internal state
    
    def __post_init__(self) -> None:
        self._config_path = Path(__file__).parent / "doohickey_config.json"

@dataclass 
class DoohickeyInterfaceConfig(Doohickey):
    """Specific interface type for a doohickey with its own config."""

    name: str
    description: Optional[str] = None  # Can be specific to the tool's internal state
    
    def __post_init__(self) -> None:
        self._config_path = Path(__file__).parent / "doohickey_config.json"


# --- Doohickey Interface Implementation (Abstract Base Class for future extension) ---

class GizmoInterface(Doohickey):

    @property 
    def config(self) -> Dict[str, Any]:
        """Get the configuration dictionary."""
        return {
            'name': self.name or "Default",
            '_config': {}  # Placeholder to ensure consistency with DoohickeyConfig structure if needed
        }


# --- Doohickey Interface Implementation (Generic Tool Wrapper for 'doohickey') ---

class DoohickeyInterfaceWrapper(DoohickeyInterface):
    
    @classmethod 
    def load_config_from_json(cls, config_path: str) -> Dict[str, Any]:
        """Load configuration from a JSON file."""
        return cls.load_config(config_path).copy()


# Example Usage in __init__.py (Following the plan for Doohickey interface)

async def doohickey_client(name: str = "Default", description: Optional[str] = None, 
                         config_file: Optional[str] = None) -> DoohickeyInterface:
    """Create a new instance of the Doohickey client."""

    # Load configuration if provided or from JSON/YAML defaults
    try:
        config_data = cls.load_config(config_path=config_file)
        
        # If name is missing, use first key as default (e.g., 'name')
        doohickey_name = config_data.get('doohickey_name', None)
        
        return DoohickeyInterface(Doohickey(name=name or "Default", description=description),

    except Exception:
        raise ValueError("Invalid configuration file path.")
