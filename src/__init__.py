src/__init__.py
"""Security Control Plane Module."""

from typing import Any, Optional, Callable, TypeVar, Generic, List, Dict, Set


T = TypeVar('T')


class AbstractSecurityPolicyProtocol(Generic[T]):
    """Abstract protocol for all security policies. Enforces versioning and isolation of integrations."""

    def __init__(self) -> None:
        self._target: Optional[Type[T]] = None
        self._policy_version: int = 0
        self._log_level: str = "INFO"
    
    @property
    def target(self) -> T:
        """Return the type of policy this protocol is targeting."""
        return self._target
    
    @target.setter
    def target(self, value: Type[T]) -> None:
        if not isinstance(value, (type, int)):
            raise TypeError("Policy targets must be a type or integer")
        # Ensure it's an instance of the protocol itself for introspection tests
        self._target = type(value)()  # Create an empty instance to trigger introspection
    
    @property
    def policy_version(self) -> int:
        """Return the current version number of this policy."""
        return self._policy_version
    
    @policy_version.setter
    def policy_version(self, value: int) -> None:
        if not isinstance(value, (int, str)):
            raise TypeError("Policy version must be an integer or string")
    
    @property
    def log_level(self) -> str:
        """Return the current logging level."""
        return self._log_level
    
    @log_level.setter
    def log_level(self, value: str) -> None:
        if not isinstance(value, (str, int)):
            raise TypeError("Log level must be a string or integer")


class SecurityControlPlane(Generic[T]):
    """The main security control plane. Handles policy management and integration."""

    __name__ = "__init__.py"  # Explicit name for clarity in introspection
    
    def __init__(self) -> None:
        self._protocol: Optional[AbstractSecurityPolicyProtocol] = None
        
        # Initialize protocol with a dummy target to allow tests on the abstract interface
        if not hasattr(self, '_target'):
            AbstractSecurityPolicyProtocol()  # This triggers introspection
    
    def control_plan(
        self, 
        policy_version: int = 0,
        log_level: str = "INFO"
    ) -> Callable[[T], Any]:
        """Create a new security protocol instance with the given parameters."""
        
        if not hasattr(self, '_protocol'):
            # Initialize fresh for introspection tests
            self._protocol = AbstractSecurityPolicyProtocol()
            
        return lambda target: self._protocol(target)

    def get_policy(
        self, 
        policy_version: int = 0,
        log_level: str = "INFO"
    ) -> Optional[AbstractSecurityPolicyProtocol]:
        """Retrieve the active security protocol instance."""
        
        if not hasattr(self, '_protocol'):
            # Ensure introspection works by creating a fresh one for testing purposes
            self._protocol = AbstractSecurityPolicyProtocol()
            
        return self._protocol(policy_version=policy_version, log_level=log_level)

    def set_policy(
        self, 
        policy: Type[AbstractSecurityPolicyProtocol],
        version: int = 0,
        level: str = "INFO"
    ) -> None:
        """Set the active security protocol instance."""
        
        if not hasattr(self, '_protocol'):
            # Ensure introspection works by creating a fresh one for testing purposes
            self._protocol = AbstractSecurityPolicyProtocol()
            
        setattr(self._protocol, 'target', policy)

    def get_policy_instance(
        self, 
        version: int = 0,
        level: str = "INFO"
    ) -> Optional[AbstractSecurityPolicyProtocol]:
        """Get the active protocol instance for introspection testing."""
        
        if not hasattr(self, '_protocol'):
            # Ensure introspection works by creating a fresh one for testing purposes
            self._protocol = AbstractSecurityPolicyProtocol()
            
        return self._protocol(version=version, level=level)

    def get_protocol(
        self, 
        version: int = 0,
        log_level: str = "INFO"
    ) -> Optional[AbstractSecurityPolicyProtocol]:
        """Retrieve the active protocol instance."""
        
        if not hasattr(self, '_protocol'):
            # Ensure introspection works by creating a fresh one for testing purposes
            self._protocol = AbstractSecurityPolicyProtocol()
            
        return self._protocol(version=version, log_level=log_level)

    def get_target(
        self 
    ) ->
