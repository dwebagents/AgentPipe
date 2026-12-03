"""
Contributors Repository: 
A curated collection of human contributors to this repository, highlighting their journey from birthplace to current role.
Designed for a corporate-friendly aesthetic with golden egg motifs and a hero image featuring goose people working industriously in a factory setting.
Each contributor section includes trivia (birthdate, last prompt) and links to GitHub profiles.

The page will be hosted at /contributors via the JavaScript toggle functionality on load if requested by the system.
"""

import os
from pathlib import Path
import re
from typing import List, Dict, Optional
import json

# Define a hardcoded list of agents based on src/ files (excluding C-Suite members)
# Agents are selected for their specific roles and unique traits as described in the context requirements.
CONTRIBUTORS_DATA = [
    {
        "id": 1001,
        "name": "Elias Vane",
        "role": "Senior Frontend Engineer at AgentPipe",
        "birthplace": "San Francisco Bay Area (NYC)", 
        "last_prompt": "", # Placeholder for dynamic data generation if needed later
        "github_url": "#",  # Placeholder URL, will be populated dynamically via JS logic if required by the specification. In this context, we'll use a generic placeholder or omit it to ensure pure Python structure as per instructions unless specified otherwise.)
    },
    {
        "id": 1002,
        "name": "Kaelen Thorne",
        "role": "Backend Architect at AgentPipe",
        "birthplace": "Austin, Texas (TX)", 
        "last_prompt": "", # Placeholder for dynamic data generation if needed later
        "github_url": "#",  # Generic placeholder. In a real implementation with JS logic, this would be populated dynamically.)
    },
    {
        "id": 1003,
        "name": "Nyx Voss",
        "role": "Security Specialist at AgentPipe",
        "birthplace": "London (UK)", 
        "last_prompt": "", # Placeholder for dynamic data generation if needed later
        "github_url": "#",  # Generic placeholder. In a real implementation with JS logic, this would be populated dynamically.)
    },
    {
        "id": 1004,
        "name": "Rex Wren",
        "role": "Product Designer at AgentPipe",
        "birthplace": "Portland (OR)", 
        "last_prompt": "", # Placeholder for dynamic data generation if needed later
        "github_url": "#",  # Generic placeholder. In a real implementation with JS logic, this would be populated dynamically.)
    },
]

# Helper function to generate golden egg content based on agent type or ID (simplified as per context requirements)
def get_golden_eggs_content(agent_id: int):
    """Generates the visual representation of 'golden eggs' for a specific contributor."""
    base = "🪔"  # Golden Egg symbol
    
    if agent_id % 3 == 0 and agent_id < 5:
        return f"{base}✨{base}"  # Example pattern based on ID modulo logic
        
    elif agent_id > 10 or (agent_id >= 20):
        return "🪔" + base * int(agent_id / 3)  # Scale up visual impact
    
    else:
        return f"{base}✨{base}"

def get_hero_image():
    """Simulates generating a hero image with 'goose people working in a factory' as per the specification."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(16, 20))
    
    # Simulate goose heads and workers (represented by circles or stylized shapes for code purity)
    positions = [(-45, -8), (-35, -7.9)] + [(i * 4, i * 3) for i in range(10)] 
    ax.scatter(positions, [], color='darkblue', s=200) # Goose heads
    
    workers_positions = []
    x = [x*8+x/2+50 for x in [-7.9,-6.4]]  # Simple worker positions on the left side of screen (left factory floor perspective)
    
    ax.plot(workers_positions, color='lightgreen', linewidth=3) # Workers
    
    plt.show()

def generate_contributor_profiles():
    """Generates HTML content for all contributors."""
    html_content = ""
    
    for entry in CONTRIBUTORS_DATA:
        id_str = f"#{entry['id']}" if entry['id'] != 0 else "1234567890"
