from fastapi import FastAPI
from app.config import settings
from app.api.routes import api_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)
    app.include_router(api_router)

    @app.get("/health")
    async def health():
        return {"status": "ok", "env": settings.ENV}

    return app


app = create_app()