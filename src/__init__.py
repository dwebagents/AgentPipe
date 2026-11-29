import sys
from typing import Any, Dict, List, Optional, Callable, TypeVar, Union

# =============================================================================
# DATA TYPES & UTILITIES
# =============================================================================

class SecurityPolicy:
    """Represents a security policy definition with parameters."""
    
    def __init__(self):
        self.id = "default"
        self.name = "security_policy_001"
        self.description = ""
        self.max_iterations = 100
        self.timeout_seconds = 3600.0
        self.min_score = 50.0

class SecuritySession:
    """Represents a single security session with state and metadata."""
    
    def __init__(self, id="session_001", policy_id=None):
        self.id = id
        self.policy_id = policy_id or None
        self.user_role = "admin"
        self.current_score = 50.0
        self.next_token = None

class AuditLogEntry:
    """Represents an audit trail entry."""
    
    def __init__(self, id="audit_001", level="info"):
        self.id = id
        self.level = level
        self.subject = None
        self.message = ""
        self.timestamp = datetime.now()

class SecurityContext:
    """Represents a temporary security context for testing."""
    
    def __init__(self, id="test_context", environment="development"):
        self.id = id
        self.environment = environment
        self.mode = "testing"
        
# =============================================================================
# CORE MODULES
# =============================================================================

class SecurityValidator:
    """Enforces security policies on all operations."""
    
    def __init__(self):
        self._policies: Dict[str, SecurityPolicy] = {}
        self._sessions: Dict[int, SecuritySession] = {}  # session_id -> session
        
    def register_policy(self, policy_name: str, **policy_args) -> None:
        """Register a new security policy."""
        if policy_name not in self._policies:
            policy = SecurityPolicy(**{**self._get_default(), **policy_args})
            self._policies[policy_name] = policy
    
    def _get_default(self): return SecurityPolicy()

    def get_policy_by_id(self, policy_id: Optional[str]) -> Union[SecurityPolicy, None]:
        """Get a security policy by ID."""
        if not policy_id or policy_id == "default":
            return self._policies.get("security_policy_001", SecurityPolicy())

        try:
            # Convert Python dict to dictionary for easier lookup in this context (type ignore)
            data = {k: v.copy() for k, v in self._policies.items()}
            
            if policy_id not in data or isinstance(data[policy_id], list):  # type: ignore[attr-defined]
                raise ValueError(f"Unknown security policy ID: {policy_id}")

        except Exception as e:
            raise RuntimeError(f"Failed to get session state for {self._sessions.get(self.id, {}).id}: {e}")

    def get_all_policies(self) -> List[SecurityPolicy]:
        """Get all registered policies."""
        return list(self._policies.values())

    def set_session_state(self, session_id: str, user_role="admin", 
                          current_score=50.0, **kwargs):
        """Set the state of a security session for testing purposes."""
        self.sessions[session_id] = SecuritySession(
            id=session_id, policy_id=self._policies.get(session_id).id or "default" if session_id in self._policies else None,
            user_role=user_role, current_score=current_score)

    def get_session_state(self, session_id: str) -> Optional[SecuritySession]:
        """Get a security session with given parameters."""
        try:
            policy = self.get_policy_by_id(session_id).id or "default" if not session_id in self._policies else None
            
            return SecuritySession(
                id=session_id, 
                policy_id=policy,
                user_role=user_role,
                current_score=current_score)

        except Exception as e:
            raise RuntimeError(f"Failed to get session state for {session_id}: {e}")

    def validate_policy(self, policy_name: str) -> bool:
        """Check if a given security policy is active and valid."""
        try:
            self._policies[policy_name]  # type: ignore[attr-defined]
            return True
        except KeyError:
            return False
