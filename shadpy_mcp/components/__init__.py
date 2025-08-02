"""Components module for Shadpy MCP.

This module contains the base component classes and component registry.
"""

from .base import BaseComponent, ComponentMetadata
from .registry import ComponentRegistry

__all__ = ["BaseComponent", "ComponentMetadata", "ComponentRegistry"]