from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.rules_loader import find_rule_by_doc_type
from app.services.pdf_service import extract_text_from_file, save_upload_file_tmp
from app.services.entity_extractor import EntityExtractor  
from app.services.document_validator import validate_document
from app.services.signature_verifier import verify_pdf_signature
from app.services.qr_verifier import verify_qr
from app.services.final_decision import final_decision
import os

router = APIRouter(prefix="/api/validate", tags=["Document Validation"])


@router.post("/{doc_type}")
async def validate_document_api(doc_type: str, file: UploadFile = File(...)):
    rule = find_rule_by_doc_type(doc_type.upper())
    if not rule:
        raise HTTPException(status_code=404, detail="Rule tidak ditemukan")

    tmp_path = save_upload_file_tmp(file)

    try:
        text = extract_text_from_file(file)
        entities = EntityExtractor().extract(text)

        validation = validate_document(
            entities=entities,
            rule=rule,
            raw_text=text,
            doc_type=doc_type.upper()
        )

        signature_result = None
        qr_result = None

        if file.filename.lower().endswith(".pdf"):
            signature_result = await verify_pdf_signature(tmp_path)
            # print(signature_result)
            # if signature_result["signed"]:
            #     if signature_result["valid"] and signature_result["psre_valid"]:
            #         score += 20
            #     else:
            #         issues.append("Tanda tangan elektronik tidak sah atau bukan PSrE BSSN")

        qr_result = verify_qr(tmp_path)

        final_valid = final_decision(
            validation,
            signature=signature_result,
            qr=qr_result
        )

        return {
            "doc_type": doc_type.upper(),
            "filename": file.filename,
            "entities": entities,
            "content_validation": validation,
            "digital_signature": signature_result,
            "qr_verification": qr_result,
            "final_valid": final_valid
        }

    finally:
        os.remove(tmp_path)
