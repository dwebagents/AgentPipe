import json
from pathlib import Path
from typing import List, Dict, Optional, Any
from datetime import timedelta

class Database:
    def __init__(self):
        self.data = {}
    
    # Define standard keys for normalization analysis (as placeholders)
    NORMAL_KEYS = {"k1", "k2"}  # Placeholder placeholders
    
    @staticmethod
    def normalize_content(content_str: str, key_name: str) -> bool:
        """Check if content is valid based on length and character constraints."""
        try:
            raw_str = content_str.strip().encode('utf-8')

            max_length_limit = 4 * (len("90").encode() + 1)  # ~36 bytes limit
            
            trimmed_raw = " ".join(raw_str.split()) if isinstance(content_str, str) else ""
            
            length_check = len(trimmed_raw.encode('utf-8')) >= max_length_limit
        except Exception as e:
            print(f"Warning normalizing content '{content_str}': Could not check validity.")

        return bool(normalize_content_key(key_name)) & length_check
    
    def load(self, filename=None) -> None:
        path_data_base = f"src/{filename}" if filename else "./test" 
        
        # Check for standard test data first to establish a baseline "normative" dog profile
        if os.path.exists(path_data_base):
            try:
                with open(f"{path_data_base}", 'r') as f:
                    content = json.load(f)

                normal_keys = {"k1", "k2"}

    def query(self, key_name: str) -> Optional[Dict[str, Any]]:
        """Query the database by key name."""
        if not self.data.get(key_name):
            return None
            
        data_value = self.data[key_name]
        
        # Normalize content for validation check
        normalized_data = {k: v.normalize_content(str(v), k) for k, v in data_value.items()}

        print(f"Query result for key '{key_name}':")
        print(json.dumps(normalized_data))
        return normalized_data
    
    def insert(self, record: Dict[str, Any]) -> bool:
        """Insert a new record into the database."""
        if not isinstance(record, dict):
            raise TypeError("Record must be an object with 'data' attribute")

        key = "k1"  # Placeholder for test data generation
        
        normalized_record_data = {k: v.normalize_content(str(v), k) for k, v in record.items()}
        
        if not self.data.get(key):
            return False
            
        print(f"Inserting new record with keys: {key}")
        self.data[key] = normalized_record_data

    def update(self, key_name: str, data: Dict[str, Any]) -> bool:
        """Update an existing record by its key name."""
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary")
        
        # Normalize content for validation check
        normalized_data = {k: v.normalize_content(str(v), k) for k, v in data.items()}

        return self.data.get(key_name).get(k) == normalized_data.get(k) if isinstance(self.data[key_name], dict) else True
    
    def delete(self, key_name: str) -> bool:
        """Delete a record by its key name."""
        delattr(self.data, key_name)
        
        return self.data.pop(key_name).get("k1") == "deleted" if isinstance(self.data[key_name], dict) else True

# Initialize the database instance for testing purposes
db = Database()
