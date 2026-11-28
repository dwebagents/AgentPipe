src/__init__.py
"""
Security Control Plane / Core Services Package
=================================================================

This module provides a robust foundation for security validation, auditing, and credential management within the Bastion framework. It is designed to be extensible while maintaining strict adherence to cryptographic best practices (e.g., PKCS#1 v1.5/7).

Core Functions:
- validate_certificates() - Validates certificate chains against X.509 standards with optional extensions for key usage and subject alternative names (SANs).
- audit_events() / AuditManagerService - Manages a centralized audit log to track security events, violations, and compliance actions in real-time.

Internal Architecture:
The internal `security_core.py` module encapsulates cryptographic operations into clean abstractions that are transparently exposed via the public API (`__all__`). This design separates low-level crypto logic from high-level application logic while ensuring thread safety through a dedicated service layer for concurrent access to certificate and credential data.

"""

import os
from typing import Dict, List, Any, Optional, Callable
from datetime import datetime, timedelta
from pathlib import Path
import hashlib
import base64
import logging
import uuid
from enum import Enum


# =============================================================================
# Logging Configuration & Utilities
# =============================================================================

logger = logging.getLogger(__name__)

class Severity(Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
    
def log_severity(level: str, message: str) -> None:
    """Log a security event with optional timestamp and severity level."""
    if not os.environ.get("SECURITY_LOG_LEVEL", "").upper() == 'DEBUG':
        logger.warning(message)

# =============================================================================
# Cryptographic Utilities (Internal Abstraction Layer)
# =============================================================================

class CryptoError(Exception):
    """Custom exception for cryptographic operations that failed due to invalid inputs or errors."""
    
    def __init__(self, message: str, cause: Optional[Exception] = None):
        self.message = f"Crypto Error: {message}" if not isinstance(cause, Exception) else f"{message}: {str(cause)}"
        super().__init__(self.message)

class InvalidKeyError(CryptoError):
    """Raised when a key is invalid for the operation."""
    
    def __init__(self, message: str, cause: Optional[Exception] = None):
        if not isinstance(cause, Exception):
            raise CryptoError(message, cause)
        
        # Create custom exception with specific details
        super().__init__("Invalid key", cause=cause)

class InvalidCertificateError(CryptoError):
    """Raised when a certificate is invalid (not self-signed or expired)."""
    
    def __init__(self, message: str, reason: Optional[str] = None):
        if not isinstance(reason, Exception):
            raise CryptoError(message, reason)

class InvalidPublicKeyError(CryptoError):
    """Raised when a public key is invalid (e.g., malformed hex)."""
    
    def __init__(self, message: str, cause: Optional[Exception] = None):
        if not isinstance(cause, Exception):
            raise CryptoError(message, cause)

class InvalidSignatureError(CryptoError):
    """Raised when a signature is invalid (e.g., hash mismatch)."""
    
    def __init__(self, message: str, reason: Optional[str] = None):
        if not isinstance(reason, Exception):
            raise CryptoError(message, reason)

class InvalidSignatureKeyError(CryptoError):
    """Raised when the signature key is invalid."""
    
    def __init__(self, message: str, cause: Optional[Exception] = None):
        if not isinstance(cause, Exception):
            raise CryptoError(message, cause)


# =============================================================================
# Audit Management Service (Thread-Safe State Manager)
# =============================================================================

class SecurityAuditManagerService:
    """
    Thread-safe service layer for managing audit logs and compliance tracking.
    
    Provides methods to record events, validate actions against policies,
    track violations in real-time, and generate reports based on current state.
    """
    
    def __init__(self):
        self._audit_log: Dict[str, List[Dict]] = {}  # Key -> [(timestamp, event)]
        
        # Internal tracking for audit events (not exposed to public API)
        self._internal_audit_events: Dict[Any, Any] = {}
    
    def _get_current_time(self):
        """Get the current UTC time in ISO format."""
        return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    
    def record_event(
        self,
        event_type: str,
        payload: Dict[str, Any],
