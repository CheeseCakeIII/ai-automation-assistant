# docker/Dockerfile
FROM python:3.12-slim

# отключаем лишний мусор
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# код
COPY app ./app
COPY prompts ./prompts

# порт FastAPI
EXPOSE 8000

# запуск
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]