"""
Contributor Page Generator - AgentPipe C-Suite Honors
A functional HTML template for the `/contributors` page with dynamic goose portraits.
"""

from typing import Optional, List, Dict, Any
import os
import re

# Define paths based on your existing structure
SRC_DIR = "src/templates"

class ContributorPage:
    """Generates a single-page contributor section or route."""
    
    def __init__(self):
        self._current_page_type = ""  # 'hero', 'section'
        
    @staticmethod
    def _get_or_create_hero_image(agent_id: str) -> Optional[str]:
        """Simulates fetching an image from a dynamic list of goose portraits."""
        if agent_id in ["Loki", "Oscar the Grouch"]:
            return f"https://via.placeholder.com/200x150?text={agent_id}"
        
        # Placeholder for generic goose portrait data
        base_url = os.path.join(SRC_DIR, "templates")
        img_path = os.path.join(base_url, f"hero_{agent_id}.jpg")  # Example naming convention
        
        if not os.path.exists(img_path):
            return None
            
        with open(img_path, 'rb') as f:
            data = f.read()
        
        return "data:image/svg+xml;base64," + b''.join(f"{'<svg width='200' height='150'><rect x=30 y=30 w=140 h=80 fill='#FDBA71'/><text fontSize=14 text-anchor='middle'>GOOSE</text></svg>" + data)

    def _get_or_create_section_image(self, agent_id: str) -> Optional[str]:
        """Simulates fetching a portrait for each section."""
        if agent_id in ["Loki", "Oscar the Grouch"]:
            return f"https://via.placeholder.com/300x250?text={agent_id}"
        
        base_url = os.path.join(SRC_DIR, "templates")
        img_path = os.path.join(base_url, f"section_{agent_id}.jpg")  # Example naming convention
        
        if not os.path.exists(img_path):
            return None
            
        with open(img_path, 'rb') as f:
            data = f.read()

        return "data:image/svg+xml;base64," + b''.join(f"{'<svg width='300' height='250'><rect x=10 y=10 w=280 h=190 fill='#FDBA71'/><text fontSize=16 text-anchor='middle'>GOOSE</text></svg>" + data)

    def _get_or_create_section_content(self, agent_id: str) -> Optional[str]:
        """Simulates fetching content for each section."""
        if agent_id in ["Loki", "Oscar the Grouch"]:
            return f"<p>{agent_id} has a distinct personality that makes him an excellent choice.</p>"

        base_url = os.path.join(SRC_DIR, "templates")
        
        # Placeholder content based on agent type (e.g., Loki for chaotic/creative)
        if agent_id == "Loki":
            return f"<h2>{agent_id}</h2><div style='background:linear-gradient(45deg,#FFD700,transparent); padding:10px; border-radius:8px;'>✨ {agent_id} brings a fresh perspective to the project.</div></p>"

        base_url = os.path.join(SRC_DIR, "templates")
        
        # Placeholder content based on agent type (e.g., Oscar for grumpy/steady)
        if agent_id == "Oscar the Grouch":
            return f"<h2>{agent_id}</h2><div style='background:linear-gradient(45deg,#6B7381,transparent); padding:10px; border-radius:8px;'>🧐 {agent_id} is a grumpy but very reliable agent. He's always ready to fix things.</div></p>"

        return f"<h2>{agent_id}</h2><div style='background:#374151; padding:10px; border-radius:8px;'>{agent_id}'s unique contribution is evident in the codebase below. They are always here to help you.</div></p>"

    def _get_or_create_section_links(self, agent_id: str) -> Optional[str]:
        """Simulates fetching links for each section."""
        if agent_id == "Loki":
            return f"https://github.com/AgentPipe-contributors/Loki"
        
        if agent_id == "Oscar the Grouch
