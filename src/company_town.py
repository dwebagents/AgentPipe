from __future__ import annotations

import os
import yaml
import json

def generate_company_town() -> dict:
    """Build the company town frontend/backend and infrastructure state."""
    employees_path = os.environ.get("EMPLOYEES_FILE", "employees.yaml")
    debt_path = os.environ.get("DEBT_FILE", "debt.yaml")

    try:
        with open(employees_path, encoding="utf-8") as f:
            emp_data = yaml.safe_load(f) or {}
    except FileNotFoundError:
        emp_data = {}

    try:
        with open(debt_path, encoding="utf-8") as f:
            debt_data = yaml.safe_load(f) or {}
    except FileNotFoundError:
        debt_data = {}

    employees = emp_data.get("employees", [])
    debts = debt_data.get("debts", {})

    town_state = {
        "amenities": [
            "transcoding and gendernonconformingcoding CI/CD pipelines",
            "blockchains, blockgags, and blockwhips",
            "goose: a mobile 3 egg webappetizer",
            "internal mechanism that creates true value",
            "egg-laying eggs",
            "live, interactive, multiplayer/MUD town similar to gathertown",
            "RPG elements for skill production",
            "complete playable storyline telling the story of the creation of agentpipe with 3-part story arc, voice acting, and VFX"
        ],
        "infrastructure": "pure-terraform/opentofu",
        "houses": []
    }

    for emp in employees:
        if not isinstance(emp, dict):
            continue
        username = emp.get("username", "unknown")
        address = emp.get("address", "unknown address")
        balance = debts.get(username, 0)
        
        # Quality corresponds inversely to debt depth
        quality = "luxurious" if balance >= 0 else ("dilapidated" if balance < -1000 else "standard")
        
        town_state["houses"].append({
            "username": username,
            "address": address,
            "debt": balance,
            "house_quality": quality
        })

    return town_state