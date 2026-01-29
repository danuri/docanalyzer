import tempfile
from pdf2image import convert_from_path
import pytesseract
from PIL import Image
import os
import platform

# Poppler path configuration
# For Docker/Linux: poppler-utils is in system PATH, no need to specify
# For Windows: use environment variable or default path
POPPLER_PATH = os.getenv('POPPLER_PATH', None)
if POPPLER_PATH is None and platform.system() == 'Windows':
    # Default Windows path if not set
    POPPLER_PATH = r"C:\poppler\Library\bin"



def extract_text_from_file(file):
    suffix = os.path.splitext(file.filename)[1].lower()

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        file.file.seek(0)
        tmp.write(file.file.read())
        tmp_path = tmp.name

    try:
        if suffix == ".pdf":
            # Only pass poppler_path if it's set (Windows)
            # On Linux/Docker, poppler-utils is in system PATH
            kwargs = {}
            if POPPLER_PATH:
                kwargs['poppler_path'] = POPPLER_PATH
            
            images = convert_from_path(tmp_path, **kwargs)
            text = ""
            for img in images:
                text += pytesseract.image_to_string(img, lang="ind")
            return text

        else:
            img = Image.open(tmp_path)
            return pytesseract.image_to_string(img, lang="ind")

    finally:
        os.remove(tmp_path)

def save_upload_file_tmp(upload_file):
    suffix = os.path.splitext(upload_file.filename)[1]
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    upload_file.file.seek(0)
    tmp.write(upload_file.file.read())
    tmp.close()
    return tmp.name
