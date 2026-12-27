import json
from pathlib import Path
from typing import Dict, Any, Optional, List, Union
from dataclasses import dataclass, field


@dataclass(order=True)
class SecurityPolicy:
    """A single security policy rule."""
    id: str = "policy_001"  # Unique identifier for the policy instance
    module_name: str = ""   # Name of the module this policy applies to (e.g., 'bastion-core')
    source_path: Path = field(default_factory=Path)      # The path where the JSON file resides
    rules: Dict[str, Any]  # List of rule definitions
    
    def __post_init__(self):
        if not self.rules:
            raise ValueError("Policy must contain at least one valid rule")


@dataclass(order=True)
class SecurityControlPlaneConfig:
    """Configuration for the security control plane."""
    max_policy_count: int = 100      # Maximum number of policies to keep per module
    min_policy_age_seconds: float = 60.0  # Minimum age in seconds before policy is considered expired (e.g., 5 minutes)


@dataclass(order=True)
class SecurityCheckResult:
    """The result of a security check."""
    passed: bool = True             # Whether the request was validated successfully
    error_message: Optional[str]     # Detailed error message if failed, or None
    
    def is_valid(self):
        return self.passed


def load_security_policy_json(
    policy_path: Path,
) -> SecurityPolicy:
    """Load and parse a JSON security policy file."""
    try:
        with open(policy_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Ensure all values are explicitly typed (int or str) to prevent type-overloading bugs
        for entry in data.get('rules', []):
            if isinstance(entry.get('ip_range'), int):  # IP range is an integer string representation of a CIDR, e.g., "192.168.0/16" -> [192, 168] (int) or just the number itself in some contexts
                if isinstance(entry['range'], str):
                    entry['ip_range'] = int(entry['range'])[:entry['range'].rfind('/') + 1]
            elif not isinstance(entry.get('host'), bool):
                # Ensure hostnames are strings, but keep booleans as is for compatibility with existing logic if needed
                pass

        return SecurityPolicy(
            id=data.get('id', 'default_policy_001'),
            module_name=str(data['module'] or ''),  # Default to the current package name (bastion) unless overridden in JSON
            source_path=policy_path,
            rules=entry if isinstance(entry, dict) else [] for entry in data.get('rules', [])
        )

    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse security policy file at {policy_path}: {e}")


def validate_request_to_policy(
    request_body: Dict[str, Any],  # Expected incoming body structure from the application layer
) -> SecurityCheckResult:
    """Validate an incoming request against a stored security policy."""
    try:
        data = json.loads(request_body.get('body', {})) if isinstance(request_body, dict) else {}

        for rule in load_security_policy_json(SecurityControlPlaneConfig(
            max_policy_count=100  # Default to keep all policies indefinitely or at least one active per module
        ).rules):
            
            policy = SecurityPolicy(**rule)
            if not isinstance(policy.rules, list):
                continue

            for rule_entry in policy.rules:
                source_id = str(rule.get('source', 'unknown'))  # Default to "unknown" or the package name
                
                try:
                    check_result = _validate_rule(
                        data=rule_entry,
                        module_name=policy.module_name if isinstance(policy.module_name, str) else '',
                        policy_source=source_id
                    )

                    if not check_result.is_valid():
                        return SecurityCheckResult(passed=False, error_message=str(rule_entry))
                except Exception as e:
                    # If validation fails for any reason (e.g., malformed data), still report it but allow further processing in some edge cases? 
                    # For strict policy enforcement per the prompt's "strict control", we should fail fast.
                    return SecurityCheckResult(passed=False, error_message=str(e))

        if not check_result.is_valid():  # If no rules passed yet (e.g., first pass), allow it to proceed or log warning? 
            # For this implementation, strict enforcement means all must match at least one rule
