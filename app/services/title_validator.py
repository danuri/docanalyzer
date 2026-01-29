import re
# from difflib import SequenceMatcher
from rapidfuzz import fuzz


def normalize_text(text: str) -> str:
    """
    Normalisasi teks OCR:
    - Uppercase
    - Hilangkan karakter aneh
    - Rapikan spasi
    """
    if not text:
        return ""
    text = text.upper()
    text = re.sub(r"[^A-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def validate_title_keywords(
    raw_text: str,
    rule: dict,
    fuzzy_threshold: float = 85.0  # RapidFuzz uses 0-100
):
    """
    Validasi title_keywords pada dokumen.
    Mendukung alias dengan separator '|' (misal: "PROVINSI|PROVNS").
    """
    keywords = rule.get("title_keywords", [])
    if not keywords:
        return True, []

    normalized_text = normalize_text(raw_text)
    missing_keywords = []

    for keyword_entry in keywords:
        # Pecah alias jika ada (misal "PROVINSI|PROVNS")
        aliases = [normalize_text(a) for a in keyword_entry.split("|")]
        
        found = False
        for alias in aliases:
            # 1. Exact match pada seluruh teks (cepat)
            if alias in normalized_text:
                found = True
                break
            
            # 2. Fuzzy match partial pada teks (lebih lambat tapi akurat untuk OCR)
            # partial_ratio bagus untuk mencari keyword pendek di dalam teks panjang
            if fuzz.partial_ratio(alias, normalized_text) >= fuzzy_threshold:
                found = True
                break
        
        if not found:
            missing_keywords.append(keyword_entry)

    return len(missing_keywords) == 0, missing_keywords
