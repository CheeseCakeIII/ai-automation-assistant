# app/services/analyzer.py
from app.core.schemas import AnalyzeRequest, AnalysisResult
from app.services.prompts import load_prompt


class AnalyzerService:
    def __init__(self, llm):
        # llm — любой объект у которого есть async chat_json(messages) -> dict
        self.llm = llm

    async def analyze(self, req: AnalyzeRequest) -> AnalysisResult:
        system_prompt = load_prompt("analyze.system.md")

        user_text = req.text.strip()
        if req.context:
            user_text += "\n\nДоп. контекст (JSON):\n" + str(req.context)

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text},
        ]

        raw = await self.llm.chat_json(messages)
        return AnalysisResult.model_validate(raw)