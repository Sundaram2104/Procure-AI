"""
FastAPI application entrypoint.

This is the only file that assembles the app: it creates the FastAPI
instance, configures CORS so the Next.js frontend can call it, and will
register each module's router as those modules are built (Milestone 1
onward). For Milestone 0, the only route is /health, used to confirm the
server is running locally and, later, in production.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings

app = FastAPI(title="ProcureAI API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Future milestones register their routers here, e.g.:
#   from app.organizations.router import router as organizations_router
#   app.include_router(organizations_router, prefix="/api/v1/organizations")
# Intentionally not added yet — Milestone 0 has no business routes.


@app.get("/health")
def health_check() -> dict[str, str]:
    """
    Basic liveness check.

    Used locally to confirm `uvicorn app.main:app --reload` is actually
    serving requests, and later by Railway/Render to confirm the deployed
    app is healthy.
    """
    return {"status": "ok", "environment": settings.environment}
