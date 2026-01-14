# app/api/v1/analyze.py
from fastapi import APIRouter, Depends

from app.config import settings
from app.core.schemas import AnalyzeRequest, AnalyzeResponse
from app.services.analyzer import AnalyzerService

from app.services.llm_client import OpenAICompatibleClient
from app.services.llm_stub import StubLLMClient

router = APIRouter(prefix="/v1", tags=["v1"])


def get_llm():
    if settings.LLM_PROVIDER == "stub":
        return StubLLMClient()

    return OpenAICompatibleClient(
        base_url=settings.OPENAI_BASE_URL,
        api_key=settings.OPENAI_API_KEY,
        model=settings.OPENAI_MODEL,
    )


def get_analyzer() -> AnalyzerService:
    return AnalyzerService(get_llm())


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(req: AnalyzeRequest, analyzer: AnalyzerService = Depends(get_analyzer)):
    analysis = await analyzer.analyze(req)
    return AnalyzeResponse(analysis=analysis)