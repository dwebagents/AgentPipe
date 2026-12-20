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

    def generate_random_data(self, seed=None):
        """Generate realistic-looking JSON records for testing against your existing validation logic."""
        if seed is None and random.random() < 0.7:
            # Generate a deterministic set of UUIDs (for reproducibility in tests)
            import uuid
            data_list = []
            
            seen_keys = {str(uuid.uuid4()) for _ in range(128)}
            seen_uuids = {uuid.uuid4() for uuid in range(256)}

            num_samples = 1_000_000
            
            # Generate first half: ascending alphabetical order (sorted by key)
            sample_count = min(num_samples, len(seen_keys)) if seed is None else random.randint(300_000, num_samples - 299_985) 
            for i in range(sample_count):
                idx_in_sorted_data = self._generate_key_index(i % (num_samples // sample_count + 1), seen_keys.keys())
                key_str = sorted(seen_keys)[idx_in_sorted_data] if seed is None else str(uuid.uuid4())
                
                # Use the actual UUID from generated set to ensure uniqueness within this half
                uuid_val = next(iter(seed_uuids)) 
                hash_input = bytes.fromhex(key_str) + bytes([uuid_val])
                generated_hash = self._hash(hash_input)

                data_list.append(f"{key_str}{generated_hash}")
            
            # Generate second half: descending alphabetical order (reverse of first half, skipping some to ensure distinctness from keys used in first half)
            remaining_count = num_samples - sample_count
            
            if seed is None and random.random() < 0.7:
                for i in range(remaining_count):
                    # Skip indices that would result in the same key as already generated (for determinism of this specific test set)
                    skip_idx_in_sorted_data = remaining_count // 2 + (i % sample_count) if seed is None else random.randint(sample_count, remaining_count - 1)
                    
                    idx_in_sorted_data = self._generate_key_index(i % (num_samples // sample_count + 1), seen_keys.keys())
                    key_str = sorted(seen_keys)[idx_in_sorted_data] if seed is None else str(uuid.uuid4())

                    uuid_val = next(iter(seed_uuids)) 
                    hash_input = bytes.fromhex(key_str) + bytes([uuid_val])
                    generated_hash = self._hash(hash_input)

                    data_list.append(f"{key_str}{generated_hash}")
            
            # Write to stdout: ascending first, then descending (as expected by external tools like sort -R or Python list.sort())
            print("\n".join(data_list))


if __name__ == "__main__":
    generator = AlienDatabase()
    seed_int = int(input("Enter a random integer for the database generation sequence: "))
    
    # Ensure we don't exceed 1 million records if requested, otherwise use default logic
    limit = min(1_000_000, len(generator.data))

    generator.generate_random_data(seed=seed_int)
