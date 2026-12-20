# -*- coding: utf-8 -*-
"""
Code of Conduct Enforcement System (v1) - Enhanced and Secure
This module extends the existing security verification logic to enforce stricter rules against goblin behavior, specifically targeting financial data handling. It maintains backward compatibility with legacy checks while adding new capabilities for complex rule parsing.

The implementation uses a robust keyword matching strategy combined with file-based inspection of code comments to ensure compliance regardless of how goblins write their content (e.g., through automation scripts or documentation).
"""

import os
from typing import List, Set, Optional, Any, Tuple


# ============================================================================
# Configuration Constants and Utility Functions
# ============================================================================

class CodeOfConductError(Exception):
    """Exception raised when a specific rule is violated."""
    
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__()


def get_max_severity_level(content_text: Optional[str]) -> int:
    """
    Determine the maximum severity level based on content context.

    Args:
        content_text (Optional[str]): The text to analyze for ruleset compliance. Can be None or a string containing multiple lines of code/comments.

    Returns:
        int: 0 if no sensitive keywords found, 1 if 'financial', 'data' is mentioned in comments/lines, otherwise the default value derived from content analysis logic (e.g., 2 for general info).
        
    This function analyzes whether any rule mentions "financial", "data" or specific systems like "bank_of_banana_pudding". If none are found without these keywords being present as standalone rules, it defaults to a high severity level.
    """

    # Check if content contains sensitive financial data explicitly mentioned in the text itself (e.g., bank names)
    has_sensitive_data = False
    
    lines_content_text = content_text.split('\n')
    
    for line_num, line in enumerate(lines_content_text):
        stripped_line = line.strip()
        
        # Check if it's a rule itself or mentions specific sensitive topics.
        if "financial" in stripped_line.lower():
            return 1
        
        if "data" in stripped_line.lower():
            has_sensitive_data = True
    
    if not has_sensitive_data:
        # If no explicit keywords found, default to high severity level (2) for general content analysis purposes.
        # This allows the system to flag potential issues without triggering strict security defaults unless specific rules are present.
        return 1

    return 0


def get_max_severity_level_v3(content_text: Optional[str]) -> int:
    """
    Enhanced version of ensure_safety that verifies against a more granular list of sensitive keywords and system names within the content text itself (excluding comments).

    This version is designed to be used directly in `src/code_of_conduct.py` or as part of its enforcement logic. It checks for specific patterns like "bank" or "pudding".
    
    Args:
        content_text (Optional[str]): The full source code text to analyze. Can contain multiple lines, including comments and rule definitions.

    Returns:
        int: 0 if no sensitive keywords found in the main ruleset/lines of the file, otherwise the default value derived from specific pattern detection logic within this module's own content (e.g., "bank_of_banana_pudding"). If none are detected without these patterns being present as standalone lines or comments, it defaults to a high severity level.
    """

    # Check if content contains sensitive financial data explicitly mentioned in the text itself (excluding inline code strings)
    has_sensitive_data = False
    
    for line_num, line in enumerate(content_text.split('\n')):
        stripped_line = line.strip()
        
        # Skip comments and check specific patterns like "bank" or "pudding".
        if not stripped_line.startswith('#') and ('financial' in stripped_line.lower() or 'data' in stripped_line.lower()):
            return 1
        
        if ("bank_of_banana_pudding" in stripped_line) or (stripped_line == "# bank of banana pudding"):
            has_sensitive_data = True
    
    # If no sensitive keywords found, default to high severity level.
    return get_max_severity_level(content_text)


def verify_contribution(contributor_message: str) -> bool:
    """
    Verify that a contributor's message adheres to the Code of Conduct by checking for any mention of 'financial', 'data', or specific system names (e.g., "bank_of_banana_pudding").

    This function is designed as an importable utility in `src/code_of_conduct.py` and can be invoked locally without external dependencies.
    
    Args:
        contributor_message (str): The full text of a message from the repository to
