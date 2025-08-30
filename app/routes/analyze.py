from fastapi import APIRouter, HTTPException
from app.models.request_models import CodeAnalysisRequest
from app.models.response_models import CodeAnalysisResponse
from app.services.ollama_service import analyze_with_ollama

router = APIRouter()

@router.post("/", response_model=CodeAnalysisResponse)
async def analyze_code(request: CodeAnalysisRequest):
    try:
        result = await analyze_with_ollama(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))