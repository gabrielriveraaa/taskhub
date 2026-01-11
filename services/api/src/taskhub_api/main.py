from fastapi import FastAPI
from taskhub_api.core.logging import configure_logging
from taskhub_api.routes.health import router as health_router
from taskhub_api.routes.jobs import router as jobs_router

def create_app() -> FastAPI:
    configure_logging()
    app = FastAPI(title="TaskHub API")
    app.include_router(health_router)
    app.include_router(jobs_router, prefix="/jobs", tags=["jobs"])
    return app

app = create_app()
