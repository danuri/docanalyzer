import json
from app.config import RULE_PATH

def load_rules():
    with open(RULE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_active_rules():
    rules = load_rules()
    return [r for r in rules["documents"] if r["enabled"]]

def save_rules(payload: dict):
    with open(RULE_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
