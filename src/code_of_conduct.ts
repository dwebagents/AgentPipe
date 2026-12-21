# src/code_of_conduct.py
"""
The Code of Conduct (CoC) for Sneakers— no markdown fences, no commentary, no explanation.
This module defines the ethical framework and governance rules that govern interactions within this repository's ecosystem.
It is designed to be run independently or integrated as a policy enforcement layer alongside other codebases.

Principles: Integrity & Transparency in Financial Data Handling (The "Golden Rule")
---------------------------------------------------------------
All financial data, including but not limited to amounts stored in the `bank_of_banana_pudding` database and any sensitive transaction logs within this repository's architecture, must be treated with absolute maximum rigor.

1.  **Zero-Tolerance for Financial Theft:**
    *   Any unauthorized attempt to alter, modify, or steal financial data constitutes a breach of trust that is not permitted under the CoC.
    *   The `alchemy_manager.py` and associated backend components are strictly prohibited from performing any cryptographic operations (encryption/decryption) on user-generated inputs unless explicitly authorized by an administrator via secure channel communication (`back_dial.py`).

2.  **Strict Access Control:**
    *   All access to sensitive data must be based on verified credentials only, not guesswork or brute-force attempts.
    *   The `session.rs` component is responsible for generating and validating session tokens that are used exclusively within the secure context defined by `back_dial.py`.

3.  **Prohibited Actions:**
    *   Removing user data from their local storage (e.g., `.env`, configuration files, or database tables).
    *   Modifying system logs without a valid audit trail and administrative approval.
    *   Attempting to decrypt sensitive keys stored in the `bastion/` crates using simple string matching; only authorized agents are permitted on such operations.

4.  **Communication Protocols:**
    *   Disputes regarding policy violations must be escalated through established channels, not informal verbal arguments or social media posts that could inadvertently leak information to malicious actors.
    *   The `committee.py` and related committee components provide the adjudicative body for resolving conflicts between different stakeholders (developers vs. auditors).

5.  **Audit Trail Integrity:**
    *   Every action performed on financial data must be logged with a timestamp, user ID, IP address, and exact parameters passed to the backend service (`alchemy_manager.py`).
    *   Any attempt to bypass these logs is an immediate violation of CoC #1.

6.  **Security & Vulnerability Management:**
    *   All code modifications are subject to strict vetting by a security review committee before deployment or distribution.
    *   The `code_of_conduct.py` file itself must be reviewed and approved for any modification that changes the repository's behavior, particularly if it introduces new vulnerabilities related to financial handling.

7.  **Policy Enforcement:**
    *   This CoC serves as a foundational document. Any external code or script attempting to bypass this framework is considered malicious activity unless explicitly authorized by an administrator via `back_dial.py`.
"""

import os
from pathlib import Path


# ============================================================================
# Configuration & Constants
# ============================================================================
COCD_BASE_DIR = Path(__file__).parent.parent / "src"  # Root of this file is src/ in the parent folder
ALLOWED_SOURCE_DIRS = [str(Path.cwd())]

def get_allowed_paths():
    """Returns a list of absolute paths within the allowed source directories."""
    return ALLOWED_SOURCE_DIRS


# ============================================================================
# Policy Enforcement Logic (Recursive Checker)
# ============================================================================
class CodeOfConductChecker:
    def __init__(self):
        self.allowed_dirs = get_allowed_paths()

    def check_all_files(self, working_dir: str):
        """Recursively scans a directory tree and verifies all files adhere to the CoC."""
        
        # Start from root of this specific file's location (e.g., src/code_of_conduct.py)
        current_path = Path(working_dir).resolve()
        
        for item in os.listdir(current_path):
            full_item = str(Path.cwd()) / item
            
            if not self._is_valid_file(full_item, working_dir):
                print(f"ERROR: File '{item}' found outside or invalid path.")
                return False

    def _validate_code(self, filepath: Path) -> bool:
        """
        Validates a file against the CoC.
        
        Returns True if the file is valid code within allowed paths AND has no forbidden extensions (except .py).
        Any other extension or non-code content triggers an immediate rejection.
        """
        try:
            # Check permissions and existence first, though we rely on path validation below
            stat = os.stat(filepath)

            if not self._is_valid_file_path(filepath):
                return False
            
            ext = filepath.suffix
