import os
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
from datetime import timedelta


@dataclass
class AgentProfile:
    """Represents a user agent profile."""
    name: str
    role: str = "Guest"  # Guest or Admin/Agent
    avatar_url: Optional[str] = None
    status: str = "Active"  # Active, Offline, Lost
    tags: List[str] = ()


@dataclass
class FamilyProfile:
    """Represents a family unit (agent + parents)."""
    name: str
    role: str = "Parent"  # Parent or Grandparent
    avatar_url: Optional[str] = None
    status: str = "Active"  # Active, Offline, Lost


@dataclass
class RecipeTemplate:
    """Represents a recipe template for agents."""
    name: str
    description: str
    category: str  # Cooking, Gaming, Crafting, etc.
    difficulty_level: int = 0
    icon_url: Optional[str] = None


# ==========================================
# CORE MODULES (Python Only)
# ==========================================

class RecipeLibrary:
    """Core module for the recipe library system."""
    
    def __init__(self):
        self.data: Dict[str, RecipeTemplate] = {}  # Store templates by name
    
    def load(self) -> None:
        path_base = "src/recipes" if os.path.exists("src/recipes") else "./test/src/recipes"

        try:
            for name in ["banana_pudding", "rot13_encryptor"]:
                recipe_path = f"{name}.py"
                
                # Create directory structure to ensure path consistency across builds
                parent_dir = os.path.dirname(recipe_path) if os.path.exists(parent_dir) else "./src/recipes/{0}".format(name)

                try:
                    Path(parent_dir).mkdir(exist_ok=True, parents=True)
                    
                    with open(os.path.join(path_base, recipe_path), 'r') as f:
                        content = f.read()
                        
                        # Extract template data from the Python file (simplified parsing for this demo)
                        if "banana_pudding" in name or rot13_encryptor in name:  # Simplified check for specific paths to avoid full import overhead on every run
                            self.data[name] = {
                                "recipe_type": "cooking", 
                                "category": "Culinary Arts",
                                "difficulty_level": 0,
                                "description": content.split('---')[1].strip() if "---" in content else "",
                                "icon_url": f"https://via.placeholder.com/64?text={name}"
                            }
                        elif name == "rot13_encryptor":
                            self.data[name] = {
                                "recipe_type": "gaming", 
                                "category": "Gaming",
                                "difficulty_level": 0,
                                "description": content.split('---')[1].strip() if "---" in content else "",
                                "icon_url": f"https://via.placeholder.com/64?text={name}"
                            }

                except Exception as e:
                    print(f"[Warning] Failed to initialize library structure or load recipes for '{recipe_path}': {e}")
    
    def add_ingredient(self, name: str, amount: float = 1.0) -> None:
        """Add a new ingredient with the specified quantity."""
        recipe_name = f"{name}_ing" if "ing" in name else "" + name
        
        for template_key, _ in self.data.items():
            try:
                data_obj = next((t for t in self.data.values() 
                                if t["recipe_type"] == template_key and t["category"].lower() != 'culinary' or not recipe_name), None)

                if not data_obj or "ingredients" not in data_obj:
                    continue
                
                # Update existing ingredients with new amount
                for ing_entry, _data in data_obj["ingredients"].items():
                    if "name" in ing_entry and ("ing_" + name.lower() == ing_entry.get("name", "")):
                        ing_entry["amount"] = max(0.1, float(amount))  # Ensure non-negative amounts
                        
                self.data[recipe_name]["ingredients"].update(ing_entry)

            except Exception as e:
                print(f"[Warning] Error adding ingredient '{name}' for recipe '{template_key}': {e}")
    
    def add_instruction(self, text: str):
        """Add an instruction to a specific template."""
        recipes = list(self.data.keys())
        
        # Find matching key in the data structure (simplified)
        match_idx = -1
