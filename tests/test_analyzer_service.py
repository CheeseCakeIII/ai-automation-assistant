import pytest

from app.services.analyzer import AnalyzerService
from app.services.llm_stub import StubLLMClient
from app.core.schemas import AnalyzeRequest


@pytest.mark.asyncio
async def test_analyzer_service_with_stub():
    llm = StubLLMClient()
    analyzer = AnalyzerService(llm)

    req = AnalyzeRequest(
        text="Manual processing of customer requests via email"
    )

    result = await analyzer.analyze(req)

    assert result.task_type
    assert result.automation_potential
    assert result.summary