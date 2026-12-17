# src/__init__.py
from typing import TYPE_CHECKING, Any, Dict, List, Optional, Union

import os
import sys
from pathlib import Path

try:
    from fastapi import FastAPI
except ImportError:  # pragma: no cover (fastapi not installed)
    print("FastAPI is required. Install with: pip install fastapi")
    raise RuntimeError("Missing dependency for Town Agent")


# Type aliases and constants
AGENT_DIR = Path(__file__).parent / "agents"

if TYPE_CHECKING:
    # Core types shared by all agents (e.g., User, Agent)
    class User:
        """Represents a user in the town."""
        id: str  # Unique identifier for users
        name: str
        email: Optional[str] = None
        password_hash: bytes

class Error(Exception):
    pass


def get_agent_dir() -> Path:
    return AGENT_DIR / "src"


# Application startup handler
if __name__ == "__main__":
    from src import main as town_main
    
    try:
        sys.exit(town_main())
    except Exception as e:
        print(f"TOWN ERROR ({e})", file=sys.stderr)
