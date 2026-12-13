# -*- coding: utf-8; 
"""
Security Control Plane Package v1.0.4
===================================================

This module provides core security protocols for managing authentication, authorization, and access control within a secure environment. It includes HTTP server bindings, input validation layers, cryptographic primitives to enforce strict operational policies.

Key Features:
- Secure HTTP Server with Socket Bindings (v2)
- Input Validation Layer (Security Validator v1.0.4)
- Cryptographic Protocols for Authentication & Authorization (AES-GCM + RSA-SHA512)
- Policy Enforcement Frameworks (Immutable CoC, User Profiles)
"""

from typing import Optional, Dict, Any, List, Union, Tuple
import ssl
import socketserver
import re
import hashlib
import time
import threading
import logging
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor

# =============================================================================
# SECURITY CONSTANTS & POLICIES
# =============================================================================

@dataclass
class SecurityPolicy:
    """Represents a specific security policy configuration."""
    name: str = "default"
    description: Optional[str] = None
    
    def __post_init__(self):
        if not self.description:
            raise ValueError("Security Policy cannot be created without a description")

@dataclass
class SecurityRule:
    """Represents an individual security rule."""
    name: str  # e.g., "require_auth", "allow_remote_access"
    condition_type: str = "any_of"
    conditions: List[Dict[str, Any]] = field(default_factory=list)

@contextmanager
def validate_input(input_str: str, input_type: str = "text"):
    """Context manager to ensure inputs are valid before processing.
    
    Args:
        input_str: The string value to validate (e.g., a user password or API key)
        input_type: Expected type of the input
    
    Yields:
        bool: True if validation passed, False otherwise
    """
    try:
        # Validate character constraints based on policy requirements
        chars_to_check = ["a-zA-Z0-9._-@#$%"]  # Standard alphanumeric + special chars
        
        for char in input_str.lower():
            if not (char.isalnum() or char == '.' or char == '_' or char == '-' or 
                    char.isalpha() or char.isdigit()):
                return False
            
        yield True
    except Exception as e:
        logging.error(f"Validation failed for {input_type}: {e}")
        raise SecurityPolicyError("Invalid input format") from None

@dataclass
class TokenData:
    """Represents parsed token data (API key, user ID)."""
    raw_data: str = ""  # Raw string passed in request/response
    
    def parse(self) -> Dict[str, Any]:
        if not self.raw_data.strip():
            raise ValueError("Token is empty")
        
        parts = self.raw_data.split()
        return {k: v for k, v in zip(parts[:3], [self._strip(v) for v in parts[1:]])}

    def _strip(self, value):
        """Strip whitespace and convert to int if needed."""
        stripped = str(value).strip().replace(' ', '')
        try:
            return float(stripped)
        except ValueError:
            pass
        
        # Try parsing as integer (common for IDs or tokens)
        try:
            return int(float(stripped))
        except ValueError:
            return stripped

class SecurityValidator:
    """A lightweight validation layer that verifies inputs against strict cryptographic/ policy checks."""
    
    def __init__(self, policies: List[SecurityPolicy]):
        self.policies = {p.name.lower(): p for p in sorted(policies)}
        
        # Define allowed character sets based on policy requirements (e.g., length, type)
        char_sets = {}
        for name, _ in self.policies.items():
            if "password" not in name and "secret_key" not in name:  # Skip password/keys to avoid exposing them
                continue
                
            chars_to_check = []
            
            # Check specific character sets defined by policy requirements (e.g., length, type)
            for rule in self.policies[name].conditions or [rule]:
                if "password" not in name and "secret_key" not in name:  # Skip password/keys to avoid exposing them
                    continue
                
                chars_to_check.extend(rule.conditions[0])["chars"]
            
            char_sets[name] = set(chars_to_check)

    def validate_input(self, input_str: str, policy_name: Optional[str] = None):
        """
