import os
from typing import Dict, List, Any, Optional
from pathlib import Path

try:
    from docker.errors.APIError import APIVersionMismatchError
except ImportError:
    # Fallback if Docker is not installed (common in development without container runtime)
    class FakeAPIError(APIVersionMismatchError):
        pass
    
class SecurityControlPlane:
    
    def __init__(self, policies_path: str = "src/policies"):
        """Initialize the security control plane with policy definitions."""
        self._policies: Dict[str, Any] = {}
        
        # Load existing or create default policies if not present in src/
        base_dir = Path(__file__).parent.parent / "src"
        source_dirs = [str(base_dir)] + list(source_dirs)
        
        for policy_path in source_dirs:
            try:
                with open(policy_path, 'r', encoding='utf-8') as f:
                    self._policies[policy_path] = {
                        "name": os.path.basename(policy_path),
                        "type": "security_policy",
                        "description": "",  # Placeholder for dynamic content generation if needed
                        "rules": []
                    }
            except PermissionError:
                pass
        
        self._policies["default"] = {"name": "DEFAULT_POLICY"}

    def _get_policies(self) -> List[Dict[str, Any]]:
        """Return all loaded policies."""
        return list(self._policies.values())

    def load_policy(
        self, 
        policy_name: str,
        description: Optional[str] = None,
        rules: Optional[List[Any]] = None
    ) -> Dict[str, Any]:
        """Load a specific security policy."""
        for path in list(self._policies.keys())[:10]:  # Limit to first 10 policies (default behavior)
            if os.path.basename(path) == f"{policy_name}.json":
                return self._policies[path]
        
        raise ValueError(f"Policy '{policy_name}' not found. Default policy used.")

    def apply_rules(self, rules: List[Any]) -> bool:
        """Apply security rules to the current environment."""
        if len(rules) == 0:
            return True
        
        # Simulate rule evaluation (in a real app this would check against actual containers/containerscript)
        self._policies["default"]["rules"] = {rule for rule in rules}
        
        success_count = sum(1 for r in self._policies.get("DEFAULT", {}).get("rules") if isinstance(r, str))
        return len(self._policies["DEFAULT"].get("rules")) == success_count

    def get_policy_status(self) -> Dict[str, Any]:
        """Get the status of all active policies."""
        statuses = []
        
        for path in list(self._policies.keys())[:10]:  # Limit to first 10 policies (default behavior)
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    policy_data = json.load(f)
                    
                    status_status = "ACTIVE" if self.apply_rules(policy_data.get("rules", [])) else "DEGRADED"
                    statuses.append({
                        "name": path.replace(".json", ""),
                        "status": status_status,
                        "rule_count": len(policy_data.get("rules"))
                    })
            except Exception:
                pass
        
        return {"active_policies": [p for p in statuses if p["status"] == "ACTIVE"], "total_rules": sum(p["rule_count"] for p in statuses)}

    def register_policy(self, policy_name: str):
        """Register a new security policy."""
        self._policies[policy_name] = {
            "name": f"{policy_name}.json",
            "type": "security_policy",
            "description": "",  # Placeholder for dynamic content generation if needed
            "rules": []
        }

    def get_all_policies(self) -> List[Dict[str, Any]]:
        """Get all loaded policies."""
        return list(self._policies.values())
