from app.services.institution_validator import validate_institution
from app.services.title_validator import validate_title_keywords
from app.utils.fuzzy_utils import similarity

def validate_document(entities: dict, rule: dict, raw_text: str, doc_type: str):
    score = 100
    issues = []

    required_entities = rule.get("required_entities", [])
    score_threshold = rule.get("score_threshold", 0)

    # === CEK TITLE KEYWORDS ===
    title_ok, missing_titles = validate_title_keywords(raw_text, rule)
    if not title_ok:
        issues.append(
            f"Judul / kata kunci tidak lengkap: {', '.join(missing_titles)}"
        )
        score -= 20

    # === CEK ENTITY WAJIB ===
    for field in required_entities:
        if field not in entities or not entities[field].get("value"):
            issues.append(f"{field} tidak ditemukan")
            score -= 10

    score = max(score, 0)

    return {
        "valid": score >= score_threshold,
        "score": score,
        "threshold": score_threshold,
        "issues": issues
    }

