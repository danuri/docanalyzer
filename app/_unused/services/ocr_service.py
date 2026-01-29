import pytesseract
from pdf2image import convert_from_bytes

def extract_text_from_pdf(file_bytes) -> str:
    pages = convert_from_bytes(file_bytes.read())
    text = ""

    for page in pages:
        text += pytesseract.image_to_string(page, lang="ind")

    return text.upper()
