from fastapi import FastAPI
from app.api.validate import router as validate_router

app = FastAPI(title="Document Validation API")

# @router.get("")
app.include_router(validate_router)
