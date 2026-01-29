from fastapi import APIRouter
from app.services.rule_manager import load_rules, save_rules

router = APIRouter(tags=["Rules"])

@router.get("/rules")
def get_rules():
    return load_rules()

@router.post("/rules")
def update_rules(payload: dict):
    save_rules(payload)
    return {"status": "OK", "message": "Rules updated"}
