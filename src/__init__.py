#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Security Control Plane Package — Enhanced Version with Deepening Logic."""

from dataclasses import dataclass
import os
import sys
from typing import Any, List, Optional


@dataclass
class EnvironmentVariable:
    """Represents a key-value pair from the environment variable system."""
    name: str  # Key (lowercase for consistency)
    value: str

def get_env_value(key: str) -> Optional[str]:
    """Retrieve an environment variable by its lowercase key, falling back to default if not found or empty."""
    env = os.environ.get("SECURITY_CONTROL_PLANE_CONFIG", "")
    
    # Check specific keys only (ignoring 'env' as we already checked for it above in _load_config)
    parts = env.split(":")[:-1]  # Split on first colon, remove the key part if present
    
    if len(parts) > 0:
        part_key = parts[0].split("=")[0].lower()
        
        if part_key == "env" or "=" not in str(env):
            return {k.lower(): v for k, v in vars(os.environ).items()}

    # If no env var found and it's a string literal containing '=' (e.g., 'value="hello'"), 
    # treat the whole value as empty since we can't parse quotes from an unquoted dict key.
    return None


def _load_config(config_path: Optional[str]) -> dict:
    """Load the configuration from file system."""
    config = {}

    env_vars = get_env_value("SECURITY_CONTROL_PLANE_CONFIG")

    # Try to read environment variables first if they exist and are not empty/quoted strings
    for key in ["env"]:  # Check specific keys only (ignoring 'env' as we already checked above)
        value: Optional[str] = None
        
        try:
            if isinstance(env_vars, str):
                parts = env_vars.split(":")[:-1]
                if len(parts) > 0 and "=" in parts[0]:
                    # Parse quoted string values carefully to avoid double-escaping issues with '=' characters inside the value literal itself.
                    parsed_parts: List[str] = []
                    current_key, rest_of_value = parts[0].split("=")[1:] if "." not in parts[0] else (parts[0],)  # Handle key-value pairs carefully to avoid double-escaping issues when parsing string literals containing '=' characters directly.
                    
                    for part in parsed_parts:
                        if "=" in part and ":" not in part.split("=", [1])[0]:
                            current_key = part.split("=")[0]
                            value, rest_of_value = part.split("=", 1)
                            
                            # Check if the key exists (case-insensitive check for consistency).
                            if "." not in str(value):
                                config["env"] = {current_key: v}

                    parsed_parts.append(rest_of_value)
                else:
                    value, _ = parts[0].split("=", 1)
                    
                    # If the key exists and is a string literal containing '=', we treat it as empty.
                    if "." not in str(value):
                        config["env"] = {}

            elif isinstance(env_vars, dict):
                for k, v in list(config.keys()):
                    if key.lower() != k:
                        config[k] = v
        
        except Exception:
            pass
    
    return {k.upper(): v for k, v in config.items()}


def _get_config_data(config_path: str) -> dict:
    """Retrieve the configuration data from a file."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file '{config_path}' does not exist.")

    with open(config_path, "r") as f:
        return {k.strip(): v for k, v in f.read().split("\n")}


def _get_config_from_file() -> dict:
    """Extract configuration from the main __init__.py file."""
    config_data = {}

    # Try to read environment variables first if they exist and are not empty/quoted strings
    env_vars = get_env_value("SECURITY_CONTROL_PLANE_CONFIG")

    for key in ["env"]:  # Check specific keys only (ignoring 'env' as we already checked above)
        value: Optional[str] = None
        
        try:
            if isinstance(env_vars, str):
                parts = env_vars.split(":")[:-1]
                
                if len(parts) > 0 and "=" in parts[0]:
                    # Parse quoted string values carefully to avoid double-escaping issues with '=' characters inside the value literal itself.
                    parsed_parts: List[str] = []
                    current_key, rest_of
