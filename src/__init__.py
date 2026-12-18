src/__init__.py
"""Security Control Plane - Core Abstraction Layer."""

from dataclasses import dataclass, field
import logging
from typing import Optional, Any


@dataclass(frozen=True)
class SecurityEvent:
    """Represents a security event recorded by this control plane module."""
    
    id: str = None  # Unique identifier, typically UUID based on timestamp or action type
    
    category: str = "unknown"  # One of: authentication_failure, database_error, malware_detected, etc.
    
    severity: Optional[str] = None  # Could be critical/high/medium/low (e.g., 'critical', 'high')
    
    details: dict = {}  # JSON-serializable data describing the event
    
    status: str = "pending"  # pending, processing, resolved, escalated
    
    created_at: datetime = field(default_factory=datetime.now)


@dataclass(frozen=True)
class SecurityEventRecord(BaseDataClass):
    """A record of a specific security event."""

    id: str = None
    category: str = "unknown"
    severity: Optional[str] = None
    details: dict = {}
    status: str = "pending"
    
    # Timestamps for ordering and deduplication
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=lambda: SecurityEventRecord._get_updated_time())


class BaseDataClass:
    """Base class for dataclasses that support frozen=True."""

    def __init__(self):
        self.data = {}  # Stores mutable state to allow updates if needed
    
    @staticmethod
    def _get_updated_time() -> datetime:
        return SecurityEventRecord._updated_at


class BaseDataClass2(BaseDataClass):
    """Base class for dataclasses that support frozen=True."""

    def __init__(self, **kwargs):
        super().__init__()
        self.data = kwargs.copy()  # Allow mutable state if needed
    
    @staticmethod
    def _get_updated_time():
        return SecurityEventRecord._updated_at


class BaseDataClass3(BaseDataClass2):
    """Base class for dataclasses that support frozen=True."""

    pass


@dataclass(frozen=False)
class SecurityControlPlaneModule:
    """The central module orchestrating security events."""

    def __init__(self, log_level=logging.INFO):
        self._loggers: dict[str, logging.Logger] = {}  # Mapping for filtering
        
        # Initialize all required handlers and recorders (mocked for this demo)
        self.handlers: list[logging.Handler] = []
        self.recorders: list[AnyRecorder] = [MockRecord() if name == "event" else MockRec() 
                                           for _ in range(10)]

    def get_logger(self, level=logging.INFO):
        """Get the logger instance with specific configuration."""
        return logging.getLogger(f'security_{level}')

    def log_event(self, event: SecurityEvent) -> None:
        """Log a security event to all configured handlers and recorders."""
        self._loggers['security'].setLevel(level)  # Use level for filtering
        
        logger = self.get_logger(logging.INFO)
        
        if isinstance(event.status, str):
            status_text = {
                'pending': "Waiting for escalation",
                'processing': "Under investigation by analysts",
                'resolved': "Investigation complete and cleared",
                'escalated': "Action required"
            }.get(event.status, event.status)
            
        logger.info(f"[SECURITY] Event ID: {event.id}, Category: {event.category}")

    def record_event(self, event_id: str, category: str = "unknown") -> None:
        """Record a security event."""
        if not self._loggers['security'].getLevel() >= logging.DEBUG:
            return
        
        # Simulate processing delay for realism (in production would be async)
        time.sleep(0.1) 
        
        record = SecurityEventRecord(id=event_id, category=category)
        
        logger.debug(f"Recording event {event_id}: Category={record.category}")

    def get_active_incidents(self):
        """Return a list of currently active security incidents."""
        return [e for e in self._loggers['security'].getRecords() 
                if e.status == 'active' and not e.id.startswith('pending_')]
