from fastapi import APIRouter, UploadFile
from app.services.ocr_service import extract_text_from_pdf
from app.services.document_classifier import classify_document
from app.services.entity_extractor import EntityExtractor
from app.services.document_validator import validate_document

router = APIRouter(tags=["Validation"])

@router.post("/validate")
async def validate_document_api(file: UploadFile):
    text = extract_text_from_pdf(file.file)

    rule = classify_document(text)
    if not rule:
        return {"status": "UNKNOWN", "reason": "Dokumen tidak dikenali"}

    entities = EntityExtractor().extract(text)
    validation_result = validate_document(entities, rule)
    score = validation_result["score"]
    issues = validation_result["issues"]

    status = (
        "VALID" if score >= rule["score_threshold"]
        else "REVIEW" if score >= 60
        else "INVALID"
    )

    return {
        "doc_type": rule["doc_type"],
        "score": score,
        "status": status,
        "issues": issues,
        "entities": entities
    }
