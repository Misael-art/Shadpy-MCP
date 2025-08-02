"""Shadpy MCP - Model Context Protocol Server for Python GUI Components.

A Python-based MCP server that provides reusable GUI components for Tkinter, PyQt, and Kivy.
Inspired by Shadcn MCP but adapted for the Python ecosystem.
"""

__version__ = "0.1.0"
__author__ = "Shadpy MCP Team"
__description__ = "MCP Server for Python GUI Components"

from .server.app import create_app
from .components.registry import ComponentRegistry

__all__ = ["create_app", "ComponentRegistry"]