# AI Automation Assistant
Semantic analysis API for turning unstructured business problems into structured automation-ready models.

# OVERVIEW
AI Automation Assistant is a backend API service that analyzes free-form text descriptions of business processes and converts them into a structured, machine-readable representation suitable for automation, system design, or further engineering work.
The project demonstrates how Large Language Models (LLMs) can be used not as chatbots, but as semantic parsers between business language and technical systems.

# PROBLEM IT SOLVES
Business problems are usually described like this:
“Requests come via email, managers reply manually, copy data into tables, and sometimes forget to respond.”

Engineers, however, need this:
- task classification
- automation potential
- pain points
- inputs / outputs
- constraints
- assumptions
- clarifying questions
This project bridges that gap.

# CORE IDEA
- Human text → Semantic interpretation → Strict JSON model
- The output is validated, typed, and predictable, making it suitable for:
automation planning
system architecture
workflow generation
integration into other services

## API Example

### Request

```http
POST /v1/analyze
Content-Type: application/json

{
  "text": "Requests arrive via email. A manager replies manually, copies name and phone into a table, and sometimes forgets to respond."
}
Response
json
Копировать код
{
  "analysis": {
    "task_type": "business_process",
    "domain": "intake/triage",
    "automation_potential": "high",
    "summary": "Manual handling of incoming customer requests.",
    "pain_points": [
      {
        "name": "Manual processing",
        "why_it_hurts": "High risk of errors and wasted time."
      }
    ],
    "inputs": ["Unstructured email text"],
    "outputs": ["Structured request record"],
    "constraints": ["No external integrations in demo mode"],
    "assumptions": ["Process is email-based"],
    "clarifying_questions": [
      "How many requests are received per day?"
    ]
  }
}
```

# ARCHITECTURE
The project is intentionally LLM-provider agnostic.
LLM Providers
Stub provider (offline, deterministic, free)
OpenAI-compatible provider (optional)
Switching providers does not affect business logic.

API Layer (FastAPI)

↓

Analyzer Service

↓

LLM Client (stub / OpenAI-compatible)

↓

Strict Pydantic validation

# LLM STUB MODE (Offline)
The project supports a stub mode for:
- development without API costs
- offline demos
- CI/testing
- reproducible outputs

This ensures the project remains runnable by any reviewer

# CONFIGURATION
.env

LLM_PROVIDER=stub

OPENAI_API_KEY=

OPENAI_BASE_URL=https://api.openai.com/v1

OPENAI_MODEL=gpt-4o-mini

ENV=dev

No API key is required when using

LLM_PROVIDER=stub.

# RUNNING THE PROJECT
1)python -m venv .venv

2).\.venv\Scripts\Activate.ps1    if doesn't work do "Set-ExecutionPolicy -Scope CurrentUser RemoteSigned" and try again

3)pip install -r requirements.txt

4)see .env (select stub or open ai)

5)uvicorn app.main:app --host 127.0.0.1 --port 8000
  (auto reload if need   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000)

6)open swagger ui http://127.0.0.1:8000/docs

7)POST /v1/analyze → Try it out → Execute

# TROUBLESHOOTING
“Port already in use” (WinError 10048) DO "netstat -ano | findstr :8000"  and  "taskkill /PID <PID> /F"

# Run with Docker
docker compose up --build

Open Swagger UI:
http://localhost:8000/docs

# TECH STACK
- Python 3.12
- FastAPI
- Pydantic
- HTTPX
- Uvicorn

# WHAT THIS PROJECT DEMONSTRATES
- Using LLMs as semantic infrastructure, not chatbots
- Clean separation of concerns
- Provider-independent architecture
- Typed, validated AI outputs
- API-first design
- Production-oriented thinking

# NON-GOALS
- Building a chatbot
- Training an AI model
- UI or frontend
- Business automation itself

This project focuses on the analysis layer, not execution.

# POSSIBLE EXTENSIONS
- Automation recommendations
- Workflow step generation
- BPMN / YAML export
- Integration with task trackers
- Cost estimation for automation

# AUTHOR NOTES

This project was designed to showcase engineering judgment, system design, and realistic use of AI in backend services — even in constrained environments without paid APIs.