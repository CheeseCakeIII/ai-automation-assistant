from pydantic import BaseModel, Field
from typing import Any, Dict, List, Literal, Optional


class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=10, description="Описание процесса/задачи")
    context: Optional[Dict[str, Any]] = Field(default=None, description="Доп. контекст (опционально)")


class PainPoint(BaseModel):
    name: str
    why_it_hurts: str


class AnalysisResult(BaseModel):
    task_type: Literal["business_process", "customer_support", "data_entry", "reporting", "unknown"] = "unknown"
    domain: str = "unknown"
    automation_potential: Literal["low", "medium", "high"] = "medium"

    summary: str
    pain_points: List[PainPoint] = []
    inputs: List[str] = []
    outputs: List[str] = []
    constraints: List[str] = []
    assumptions: List[str] = []
    clarifying_questions: List[str] = []


class AnalyzeResponse(BaseModel):
    analysis: AnalysisResult