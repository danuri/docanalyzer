import re

def normalize(text: str) -> str:
    text = text.upper()
    text = re.sub(r"[^A-Z\s]", "", text)
    return re.sub(r"\s+", " ", text).strip()
