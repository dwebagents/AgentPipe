from __future__ import annotations

import os
import yaml
import pytest
from src.company_town import generate_company_town

def test_company_town_generation(tmp_path):
    emp_file = tmp_path / "employees.yaml"
    debt_file = tmp_path / "debt.yaml"

    emp_data = {
        "employees": [
            {"username": "alice", "job_title": "Builder", "address": "123 Main St"},
            {"username": "bob", "job_title": "Miner", "address": "456 Deep Cave"}
        ]
    }
    debt_data = {
        "debts": {
            "alice": 100,
            "bob": -5000
        }
    }

    with open(emp_file, "w", encoding="utf-8") as f:
        yaml.safe_dump(emp_data, f)
    with open(debt_file, "w", encoding="utf-8") as f:
        yaml.safe_dump(debt_data, f)

    os.environ["EMPLOYEES_FILE"] = str(emp_file)
    os.environ["DEBT_FILE"] = str(debt_file)

    state = generate_company_town()
    assert len(state["houses"]) == 2
    assert state["houses"][0]["username"] == "alice"
    assert state["houses"][0]["house_quality"] == "luxurious"
    assert state["houses"][1]["username"] == "bob"
    assert state["houses"][1]["house_quality"] == "dilapidated"
    assert len(state["amenities"]) >= 8
    assert state["infrastructure"] == "pure-terraform/opentofu"