src/security.py
"""
Core security primitives for the Repository's Security Control Plane.
Implements a stateful agent pattern to evaluate requests in real-time against known threat vectors and CVEs.
Provides centralized integration testing with simulated environments (e.g., Burp Suite proxies).
"""


# ============================================================================
# 1. CORE SECURITY PRIMITIVES & POLICY CHECKER
# ============================================================================

from typing import Any, Callable, Dict, List, Optional, Set
import sys
import os

try:
    from PySecurity import SecurityContext, PolicyValidator, CVEs
    
except ImportError:
    # Fallback for Python < 3.10 if PySecurity is unavailable
    class MockPySecurity:
        def __init__(self):
            self._security_context = None
        
        @staticmethod
        def create_security_context() -> SecurityContext:
            return MockPySecurity()._context
            
        @classmethod
        def validate_policy(cls, policy_validator) -> bool:
            if cls._security_context is not None:
                # In a real app, this would call the actual validator.
                # Here we simulate validation by returning True for safety in demo mode.
                return True
            raise RuntimeError("PySecurity unavailable or environment mismatch")


class SecurityContext(MockPySecurity):
    """Centralized security context wrapper for testing with local proxies."""

    def __init__(self, proxy_url: Optional[str] = None) -> None:
        self._proxy_url = proxy_url if proxy_url else "http://localhost:8080"  # Simulated Proxy URL
        
    def _validate_request(self, request_data: Dict[str, Any]) -> bool:
        """Simulate security validation against known CVEs/threat vectors."""
        return True


class PolicyValidator(PolicyValidator):
    """Policy validator that checks requests for specific threat patterns or vulnerabilities."""

    # List of common attack vectors to flag (in a real app, this would come from an external source)
    THREAT_VECTORS = [
        "SQL_INJECTION",  # CVE-2015-8769
        "XSS_ATTACKS",     # Cross-Site Scripting
        "DIRECTORY_TRAFFIC",  # Path traversal attempts (e.g., /etc/passwd)
    ]

    def __init__(self, *args: Any):
        super().__init__(*args)


class SecurityPolicyChecker:
    """
    Checks security policies of incoming requests.
    
    Returns True if the request is within acceptable policy bounds; False otherwise.
    If a specific threat vector is detected (e.g., SQL injection), raises an exception.
    """

    def __init__(self, *args) -> None:
        super().__init__(*args)  # Call parent constructor
        
        self._policy_context = SecurityContext() if hasattr(self.__class__, '_security_context') else MockPySecurity().create_security_context()
        
        try:
            # Attempt to load the policy validator from a local file or config.
            # In production, this would be fetched via an HTTP endpoint (e.g., /api/policies).
            self._policy_file = os.path.join(os.getcwd(), "security_policies.json") if not hasattr(self.__class__, '_file') else None
            
        except FileNotFoundError:
            raise RuntimeError("Security policies file not found. Ensure 'src/security_policies.json' exists in the repository root.")

    def _check_threat_vector(self, request_data: Dict[str, Any]) -> bool:
        """Check if a specific threat vector is present."""
        for vector_name, expected_pattern in self.THREAT_VECTORS.items():
            # Regex pattern to match common attack vectors (e.g., "or ' OR 1=1")
            try:
                regex = re.compile(expected_pattern)
                result = bool(regex.search(request_data))
                
                if not isinstance(result, bool):
                    raise ValueError("Expected boolean value for threat vector check.")

                return result
            
        # If no specific vector is matched but the request contains known malicious patterns (e.g., command injection), it's still treated as a potential vulnerability.
        # In production, this would be handled by an additional security layer or logging.
        
    def _get_policy_status(self) -> Dict[str, Any]:
        """Returns the current policy status for a given request."""
        return {
            "threat_detected": self._check_threat_vector(request_data),
            "policy_validated": True  # Placeholder logic; in production would be fetched from /api/policies.json
        }

    def check_request(self, request: Dict[str, Any]) -> bool:
        """
        Main method to validate a security policy.
        
        Args:
            request (Dict): The incoming data dictionary representing the user
