import json
from app.config import INSTITUTION_WHITELIST_PATH
from app.utils.text_normalizer import normalize
from app.utils.fuzzy_utils import similarity

def validate_institution(name: str):
    with open(INSTITUTION_WHITELIST_PATH, "r", encoding="utf-8") as f:
        whitelist = json.load(f)

    name_norm = normalize(name)

    best = 0
    for inst in whitelist:
        candidates = [inst["official_name"]] + inst["aliases"]
        for c in candidates:
            score = similarity(name_norm, normalize(c))
            best = max(best, score)

    return best >= 0.85
