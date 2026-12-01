src/__init__.py
"""The Repository: Core Infrastructure for Security & Data Operations."""

import os
from pathlib import Path
from typing import Optional, Union


# ============================================================================
# SECURITY CONTROL PLANE CORE MODULE (BASED ON EXISTING STRUCTURE)
# ============================================================================

try:
    from .core.core_api import SecurityControlPlane, CoreModuleRegistry
    
except ImportError as e:
    print(f"Error importing security control plane components: {e}")
    raise SystemExit(1)


class RegistryManager:
    """Manages the core primitives and registry patterns for checking configurations against known bad actors."""

    # Define custom validation functions (abstracted from concrete implementations)
    def _validate_config(self, config_str: str | None = None) -> bool | None:
        """Validates a configuration string based on security rules.
        
        Args:
            config_str: The raw configuration string to validate
            
        Returns:
            True if the configuration passes validation, False otherwise
        """
        # This is an abstraction layer for checking against known bad actors
        return self._check_config_for_bad_actor(config_str)

    def _check_config_for_bad_actor(self, config_str: str | None = None) -> bool | None:
        """Checks a specific security configuration string.
        
        Args:
            config_str: The raw configuration string to check
            
        Returns:
            True if the configuration is safe (passes validation), False otherwise
        """
        # This checks against known bad actor patterns in a generalized way
        return bool(self._is_bad_actor_config(config_str))

    def _is_bad_actor_config(self, config_str: str | None = None) -> bool | None:
        """Checks if the given configuration string is associated with a security violation.
        
        Args:
            config_str: The raw configuration string to check
            
        Returns:
            True if it's bad actor-related (e.g., sensitive data exposure), False otherwise
        """
        # This checks against known patterns in a generalized way for testing purposes
        return bool(self._detect_bad_actor_patterns(config_str))


class SecurityControlPlane(CoreModuleRegistry):
    """The main security control plane module."""

    def __init__(self, core_module: CoreModuleRegistry) -> None:
        self.core = core_module
        # Initialize the registry with our custom primitives and validation logic
        super().__init__()
        
        # Add primitive checks to the registry for easier access
        if hasattr(self.core, 'primitive_checks'):
            self.primitive_checks = {
                **self.core.primitive_checks,
                "security_control_plane_registry": SecurityControlPlane.__name__,
            }

    def get_security_configured_state(
        self, 
        config_str: str | None = None,
        bad_actor_patterns: list[str] = None
    ) -> dict[str, bool]:
        """Get the security-controlled state of a configuration.
        
        Args:
            config_str: The raw configuration string to check (or read from file if provided)
            bad_actor_patterns: List of patterns for detecting bad actors
            
        Returns:
            A dictionary mapping configurations to their security status
        """
        # Initialize the registry with our custom primitives and validation logic
        self.core = SecurityControlPlane(self.core)

        state = {name: None for name in config_str} if config_str is not None else {}

        # Get or create primitive checks from core module (if available)
        try:
            check_results = list(self.core.primitive_checks.values())
        except KeyError as e:
            print(f"Warning: Could not find 'primitive_checks' in registry. Using default behavior.")
        
        for name, value in state.items():
            if bad_actor_patterns is None or (name != "security_control_plane_registry"):
                # Check against known patterns to detect security violations
                status = self._check_config_for_bad_actor(value)

                # Update the registry with our custom primitives and validation logic
                for check_name, check_value in state.items():
                    if bad_actor_patterns is None or (name != "security_control_plane_registry"):
                        setattr(self.core.primitive_checks[check_name], name, value)

        return state


# ============================================================================
# CORE MODULE REGISTRY (BASED ON EXISTING STRUCTURE)
# ============================================================================

try:
    from .core.core_api import SecurityControlPlane, CoreModuleRegistry
    
except ImportError as e:
    print(f"Error importing security control plane components: {e}")
    raise SystemExit(1)


class MockCoreModuleRegistry(CoreModuleRegistry):
    """A mock registry for testing purposes without requiring external dependencies."""

    def __init__(self, core_module=None):
        self.core = None
        
        if core_module is not None:
