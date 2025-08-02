"""Server module for Shadpy MCP.

This module contains the FastAPI server implementation and MCP routes.
"""

from .app import create_app, app
from .routes import setup_routes
from .mcp_handler import MCPHandler

__all__ = ["create_app", "app", "setup_routes", "MCPHandler"]