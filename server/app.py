"""FastAPI main application for CodeArena.

Creates the FastAPI app with CORS middleware, includes all routers,
mounts static files, and provides a health check endpoint.
"""

import os
from datetime import datetime
from typing import Optional

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from server.config import settings
from server.database import db
from server.models import HealthResponse
from server.routes import ai_mentor, challenges, execution, progress

# ---------------------------------------------------------------------------
# Application Factory
# ---------------------------------------------------------------------------


def create_app() -> FastAPI:
    """Create and configure the FastAPI application.

    Sets up CORS middleware, includes all API routers, configures
    static file serving, and initializes the database.

    Returns:
        A fully configured FastAPI application instance.
    """
    app = FastAPI(
        title=settings.APP_NAME,
        description=settings.DESCRIPTION,
        version=settings.VERSION,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
    )

    # ------------------------------------------------------------------
    # CORS Middleware
    # ------------------------------------------------------------------
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ------------------------------------------------------------------
    # Include Routers
    # ------------------------------------------------------------------
    app.include_router(challenges.router)
    app.include_router(execution.router)
    app.include_router(progress.router)
    app.include_router(ai_mentor.router)

    # ------------------------------------------------------------------
    # Health Check
    # ------------------------------------------------------------------
    @app.get("/api/health", response_model=HealthResponse, tags=["system"])
    async def health_check() -> HealthResponse:
        """Check if the API is healthy and responsive.

        Returns:
            Health status with version and current timestamp.
        """
        return HealthResponse(
            status="healthy",
            version=settings.VERSION,
            timestamp=datetime.utcnow().isoformat() + "Z",
        )

    # ------------------------------------------------------------------
    # Static Files & SPA Fallback
    # ------------------------------------------------------------------
    web_dir = settings.STATIC_DIR

    # Mount static files if the web directory exists
    if os.path.isdir(web_dir):
        app.mount("/static", StaticFiles(directory=web_dir), name="static")

        @app.get("/", tags=["system"])
        async def serve_index() -> FileResponse:
            """Serve the main index.html for the web frontend.

            Returns:
                The index.html file response.
            """
            index_path = os.path.join(web_dir, "index.html")
            if os.path.isfile(index_path):
                return FileResponse(index_path)
            return JSONResponse(
                status_code=200,
                content={
                    "name": settings.APP_NAME,
                    "version": settings.VERSION,
                    "message": "CodeArena API is running. Web frontend not found.",
                    "docs": "/api/docs",
                },
            )

        @app.get("/{path:path}", tags=["system"])
        async def serve_spa(path: str) -> FileResponse:
            """Serve static files or fall back to index.html for SPA routing.

            Args:
                path: The requested file path.

            Returns:
                The requested file or index.html for SPA fallback.
            """
            file_path = os.path.join(web_dir, path)
            if os.path.isfile(file_path):
                return FileResponse(file_path)
            # SPA fallback: serve index.html for client-side routing
            index_path = os.path.join(web_dir, "index.html")
            if os.path.isfile(index_path):
                return FileResponse(index_path)
            return JSONResponse(
                status_code=404,
                content={"detail": "Not found"},
            )
    else:
        @app.get("/", tags=["system"])
        async def root_info() -> JSONResponse:
            """Return API information when no web frontend is available.

            Returns:
                JSON with API name, version, and documentation links.
            """
            return JSONResponse(
                status_code=200,
                content={
                    "name": settings.APP_NAME,
                    "version": settings.VERSION,
                    "message": "CodeArena API is running.",
                    "docs": "/api/docs",
                    "redoc": "/api/redoc",
                    "openapi": "/api/openapi.json",
                    "health": "/api/health",
                },
            )

    # ------------------------------------------------------------------
    # Startup & Shutdown Events
    # ------------------------------------------------------------------
    @app.on_event("startup")
    async def startup_event() -> None:
        """Initialize the database on application startup."""
        db.initialize()

    @app.on_event("shutdown")
    async def shutdown_event() -> None:
        """Close the database connection on application shutdown."""
        db.close()

    # ------------------------------------------------------------------
    # Global Exception Handlers
    # ------------------------------------------------------------------
    @app.exception_handler(404)
    async def not_found_handler(request: Request, exc: Exception) -> JSONResponse:
        """Handle 404 Not Found errors globally.

        Args:
            request: The incoming request.
            exc: The exception that was raised.

        Returns:
            JSON response with error detail.
        """
        return JSONResponse(
            status_code=404,
            content={"detail": "Resource not found"},
        )

    @app.exception_handler(500)
    async def internal_error_handler(request: Request, exc: Exception) -> JSONResponse:
        """Handle 500 Internal Server Error globally.

        Args:
            request: The incoming request.
            exc: The exception that was raised.

        Returns:
            JSON response with error detail.
        """
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    return app


# ---------------------------------------------------------------------------
# Module-level app instance
# ---------------------------------------------------------------------------
app = create_app()
