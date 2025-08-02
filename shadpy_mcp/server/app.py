"""FastAPI application for Shadpy MCP server."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from typing import Dict, Any
import logging

from ..components.registry import registry
from ..components.button import ButtonComponent
from ..components.textbox import TextBoxComponent
from ..components.list import ListComponent
from ..components.dialog import DialogComponent
from ..components.form import FormComponent
from .routes import setup_routes

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    logger.info("Starting Shadpy MCP Server...")
    
    # Register default components
    register_default_components()
    
    logger.info(f"Registered {len(registry.list_components())} components")
    logger.info("Shadpy MCP Server started successfully")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Shadpy MCP Server...")
    registry.clear()
    logger.info("Shadpy MCP Server shutdown complete")


def register_default_components():
    """Register the default GUI components."""
    components = [
        ButtonComponent(),
        TextBoxComponent(),
        ListComponent(),
        DialogComponent(),
        FormComponent()
    ]
    
    for component in components:
        registry.register(component)
        logger.info(f"Registered component: {component.metadata.name}")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    
    app = FastAPI(
        title="Shadpy MCP Server",
        description="Model Context Protocol Server for Python GUI Components",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Add custom exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc):
        logger.error(f"Global exception handler caught: {exc}")
        return JSONResponse(
            status_code=500,
            content={
                "error": "Internal server error",
                "message": str(exc),
                "type": type(exc).__name__
            }
        )
    
    # Setup routes
    setup_routes(app)
    
    return app


# Create the app instance
app = create_app()


@app.get("/")
async def root():
    """Root endpoint with server information."""
    return {
        "name": "Shadpy MCP Server",
        "version": "0.1.0",
        "description": "Model Context Protocol Server for Python GUI Components",
        "components_count": len(registry.list_components()),
        "available_frameworks": ["tkinter", "pyqt6", "kivy"],
        "endpoints": {
            "components": "/mcp/resources",
            "component_detail": "/mcp/resources/{component_name}",
            "generate_code": "/mcp/tools/generate_code",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "components_registered": len(registry.list_components()),
        "server": "running"
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "shadpy_mcp.server.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )