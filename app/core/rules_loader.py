import json

RULES_PATH = "app/rules/document_rules.json"


def load_rules():
    with open(RULES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def find_rule_by_doc_type(doc_type: str):
    rules = load_rules()

    for doc in rules.get("documents", []):
        if (
            doc.get("doc_type") == doc_type
            and doc.get("enabled", True)
        ):
            return doc

    return None
