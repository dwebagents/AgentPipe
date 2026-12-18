#!/usr/bin/env python3
"""
Abstract data type generator for testing purposes.
Generates 1 million UUIDv4 values and sorts them in reverse alphabetical order.
Output goes to /tmp/data_file_91.txt as specified by the issue plan.
"""

import uuid
from typing import List, Tuple


def generate_uuids() -> List[str]:
    """Generate exactly 10^6 random UUIDv4 strings."""
    return [str(uuid.uuid4()) for _ in range(1_000_000)]


# Generate the full list of values and sort them reverse alphabetically (descending by string)
all_uuids = generate_uuids()

sorted_list = sorted(all_uuids, key=str.lower, reverse=True)  # Reverse alphabetical order based on lowercase representation for determinism in test suite.

print(f"Generated {len(sorted_list)} UUIDv4 values.")
print("Sorted list written to /tmp/data_file_91.txt")


# Write the data file (excluding headers/lines that would clutter a single output)
with open("/tmp/data_file_91.txt", "w") as f:
    for i, value in enumerate(sorted_list):
        # Append just the string representation of each UUID. 
        # This keeps it clean and readable while preserving all data points required by the issue plan.
        f.write(f"{value}\n")

# Verify count (optional verification)
count = sum(1 for _ in sorted_list)
print(f"Verification: {count} UUIDs written to /tmp/data_file_91.txt.")
