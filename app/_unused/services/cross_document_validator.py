from rules.cross_validation_rules import CROSS_RULES
from services.fuzzy_utils import similar

def cross_validate(documents: list):
    """
    documents: list of analyzed document outputs
    """
    issues = []
    score_penalty = 0

    reference = documents[0]["entities"]

    for doc in documents[1:]:
        for field, rule in CROSS_RULES.items():
            ref_val = reference.get(field)
            cur_val = doc["entities"].get(field)

            if rule.get("mandatory") and (not ref_val or not cur_val):
                issues.append(f"{field} tidak ditemukan di semua dokumen")
                score_penalty += 10
                continue

            if ref_val and cur_val:
                if rule.get("exact"):
                    if ref_val != cur_val:
                        issues.append(
                            f"{field} tidak sama: '{ref_val}' vs '{cur_val}'"
                        )
                        score_penalty += 15

                elif rule.get("fuzzy"):
                    sim = similar(ref_val, cur_val)
                    if sim < rule["min_similarity"]:
                        issues.append(
                            f"{field} mismatch ({sim:.2f}): '{ref_val}' vs '{cur_val}'"
                        )
                        score_penalty += 10

    return {
        "issues": issues,
        "score_penalty": score_penalty
    }
