from typing import List
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.core.rules_loader import find_rule_by_doc_type
from app.services.pdf_service import extract_text_from_file
from app.services.entity_extractor import extract_entities
from app.services.document_validator import validate_document

router = APIRouter(prefix="/api/validate", tags=["Document Validation"])


@router.post("/batch")
async def validate_batch(
    files: List[UploadFile] = File(...),
    doc_types: List[str] = Form(...)
):
    if len(files) != len(doc_types):
        raise HTTPException(
            status_code=400,
            detail="Jumlah file dan doc_type harus sama"
        )

    results = []

    for index, file in enumerate(files):
        doc_type = doc_types[index].upper()

        rule = find_rule_by_doc_type(doc_type)
        if not rule:
            results.append({
                "filename": file.filename,
                "doc_type": doc_type,
                "error": "Rule tidak ditemukan"
            })
            continue

        try:
            text = extract_text_from_file(file)
            entities = extract_entities(text)
            validation = validate_document(
                entities=entities,
                rule=rule,
                raw_text=text
            )

            results.append({
                "filename": file.filename,
                "doc_type": doc_type,
                "entities": entities,
                "validation": validation
            })

        except Exception as e:
            results.append({
                "filename": file.filename,
                "doc_type": doc_type,
                "error": str(e)
            })

    return {
        "total": len(files),
        "success": len([r for r in results if "validation" in r]),
        "failed": len([r for r in results if "error" in r]),
        "results": results
    }
