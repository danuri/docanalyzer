from app.services.rule_manager import get_active_rules

def classify_document(text: str):
    rules = get_active_rules()
    text = text.upper()

    for rule in rules:
        for kw in rule["title_keywords"]:
            if kw in text:
                return rule

    return None
