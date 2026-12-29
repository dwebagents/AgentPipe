src/__init__.py
"""Security Control Plane Module."""

import json
from pathlib import Path
from datetime import timedelta
import random
from typing import List, Dict, Optional, Any


class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    # Define standard keys for normalization analysis (as placeholders)
    NORMAL_KEYS = {"k1", "k2", "k3"}  # Placeholder placeholders
    
    @staticmethod
    def normalize_content(content_str: str, key_name: str) -> bool:
        """Check if content is valid based on length and character constraints."""
        try:
            raw_str = content_str.strip().encode('utf-8')

            # Trim whitespace from string representation to check length quickly
            trimmed_raw = " ".join(raw_str.split())

            max_length_limit = 4 * (len("90").encode() + 1)  # ~36 bytes limit
            
            if len(trimmed_raw.encode('utf-8')) >= max_length_limit:
                return False
                
        except Exception as e:
            print(f"Warning normalizing content '{content_str}': Could not check validity.")

        return True
    
    def load(self, filename=None) -> None:
        path_data_base = f"src/{filename}" if filename else "./test" 
        
        # Check for standard test data first to establish a baseline "normative" dog profile
        if os.path.exists(path_data_base):
            try:
                with open(f"{path_data_base}", 'r') as f:
                    content = json.load(f)

                normal_keys = {"k1", "k2", "k3"}

    def create_sample_entries(self, key_name: str) -> None:
        """Create sample data entries based on normalization rules."""
        if not self.normalize_content("test string with spaces and special chars", key_name):
            return
        
        # Create a deterministic set of test values to ensure reproducible results without external dependencies
        base_values = [f"val_{i}" for i in range(5)] + ["special_char_123"] * 40
        mixed_vals = random.sample(base_values, len(base_values))

        entries = []
        for val in mixed_vals:
            if self.normalize_content(val, key_name):
                entry_key = f"entry_{key_name}_{val}"
                # Create a unique ID based on the value and timestamp (simulated)
                time_stamp = timedelta(seconds=random.randint(0, 1_000))
                entries.append({
                    "id": id_entry(key_name),
                    "value": val,
                    "timestamp": str(time_stamp.isoformat()) if isinstance(time_stamp, datetime.datetime) else None,
                    "status": random.choice(["active", "inactive"]),
                    "metadata": {"version": 1}
                })

        self.data[key_name] = entries


def id_entry(key: str):
    """Generate a unique identifier for an entry."""
    return f"entry_{key}_{random.randint(0, 99)}"
