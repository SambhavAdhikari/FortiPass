from fastapi import APIRouter

from app.schemas.password import PasswordRequest
from app.services.strength import analyze_password

router = APIRouter(prefix="/password", tags=["Password"])


@router.post("/analyze")
def analyze(data: PasswordRequest):
    return analyze_password(data.password)