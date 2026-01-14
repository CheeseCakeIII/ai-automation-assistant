# app/services/llm_stub.py
from typing import Any, Dict, List


class StubLLMClient:
    async def chat_json(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        # простая имитация "правильного JSON ответа"
        user_text = ""
        for m in messages:
            if m.get("role") == "user":
                user_text = m.get("content", "")
                break

        return {
            "task_type": "business_process",
            "domain": "intake/triage",
            "automation_potential": "high",
            "summary": "Stub-режим: пример анализа задачи для демонстрации работы API.",
            "pain_points": [
                {"name": "Ручная обработка", "why_it_hurts": "Много рутины и ошибок при копировании данных."},
                {"name": "Потери заявок", "why_it_hurts": "Заявки могут забыть/пропустить без статусов и контроля."},
            ],
            "inputs": ["Описание процесса (текст)", "Контекст (JSON, опционально)"],
            "outputs": ["Структурированный JSON анализа"],
            "constraints": ["Демо-режим без внешнего LLM"],
            "assumptions": ["Текст описывает бизнес-процесс обработки заявок"],
            "clarifying_questions": [
                "Какие поля нужно извлекать из письма (имя, телефон, тема, приоритет)?",
                "Куда сохранять данные (Google Sheets, CRM, БД)?",
            ],
        }