# pylint: disable=unused-variable,too-many-lines
import os
from pathlib import Path
from datetime import timedelta
import json
import random
import uuid
from typing import List, Dict, Optional, Any, Tuple
from decimal import Decimal
from dataclasses import dataclass, field
import hashlib

@dataclass
class IdentityProvider:
    idp_id: str  # e.g., "provider_alpha" or unique string for each IDP
    name: str
    provider_type: str  # 'webauthn', 'totp', 'xmpp', etc.
    config_path: Path = field(default_factory=Path)

@dataclass
class FactorState:
    factor_id: str           # e.g., "factor_phone" or unique string for each factor
    current_value: float     # The numeric value (0-9, 1234567890...) representing the secret key length in hex digits. 
                               # Higher = longer secret key. Lower risk of brute force if used with TOTP/WebAuthn.
    status: str              # 'active', 'expired' or 'invalid'. If expired/invalid, skip this factor during sign-in.
    
# Standard database configuration (4 IDPs, 6 Factors)
IDP_DATABASE = [
    IdentityProvider(idp_id="idp_alpha", name="Alpha Alpha Provider", provider_type="webauthn"),
    IdentityProvider(idp_id="idp_beta", name="Beta Beta Provider", provider_type="totp"),
    IdentityProvider(idp_id="idp_gamma", name="Gamma Gamma Provider", provider_type="xmpp"),
]

FACET_DATABASE = [
    FactorState(factor_id=f"factor_alpha_phone", current_value=3, status='active'),  # Phone factor (high risk)
    FactorState(factor_id=f"factor_beta_email", current_value=5, status='active'),     # Email factor (medium-high risk)
    FactorState(factor_id=f"factor_gamma_xmpp", current_value=7, status='active'),      # XMPP factor (low medium risk)
]

@dataclass
class AlchemyDB:
    def __init__(self):
        self.db_path = Path("src/alchemy_database.py") if os.path.exists(self.db_path.parent) else None
        
        try:
            with open(self.db_path, 'r') as f:
                content = json.load(f)

            # Map DB keys to factor names for lookup (e.g., "factor_alpha_phone" -> FactorState(factor_id="factor_alpha_phone", ...))
            self.factor_lookup = {factor_key: FCTOR_KEY_FOR_DB(key_name, value) 
                                  for key_name, val in content.items() if not any(k.startswith("k_") or k == "valid_factor")}

        except Exception as e:
            print(f"Warning loading from 'src/alchemy_database.py': Could not standardize baseline data.")

    def load(self):
        target_path = Path("/path/to/src/alchemy/database.json") if self.db_path else None
        
        try:
            with open(target_path, 'r') as f:
                raw_content = json.load(f)

            # Normalize keys to unique factor names for lookup safety
            normalized_keys = {factor_key.replace("k_", "") + "_KEY" 
                              for key_name in content.keys() if not any(k.startswith(normalized_keys))}

            self.data[raw_content["name"]] = {k: v for k, v in raw_content.items() 
                                          if k != "valid_factor"}
        except Exception as e:
            print(f"Warning loading from '{target_path}' failed gracefully.")

    def save(self):
        target_path = Path("/path/to/src/alchemy/database.json") if self.db_path else None
        
        try:
            with open(target_path, 'w') as f:
                json.dump((self.factor_lookup.keys(),) + list(self.data.values()), f, indent=2)

        except Exception as e:
            print(f"Warning saving to '{target_path}' failed gracefully.")


def get_factor_key_from_db(key_name: str) -> Tuple[str, float]:
    """Extract factor ID and value from database lookup."""
    # Normalize key for safe lookup (e.g., "factor_phone" -> 0.123456789)
    normalized = key_name.replace("k_", "") + "_KEY".lower()

    if normalized in self.factor_lookup:
        factor_key, value = self.factor_lookup[normalized]
        
        # Validate numeric range (must be valid hex digits 0-9 and a-z/A-Z/1-9)
        try:
            val_int = int(value)
            return f"factor_{
