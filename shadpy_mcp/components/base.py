"""Base component classes for Shadpy MCP."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Union
from enum import Enum


class GUIFramework(Enum):
    """Supported GUI frameworks."""
    TKINTER = "tkinter"
    PYQT5 = "pyqt5"
    PYQT6 = "pyqt6"
    KIVY = "kivy"


@dataclass
class ComponentParameter:
    """Represents a component parameter."""
    name: str
    type: str
    description: str
    default: Any = None
    required: bool = False
    options: Optional[List[Any]] = None


@dataclass
class ComponentMetadata:
    """Metadata for a GUI component."""
    name: str
    description: str
    category: str
    frameworks: List[GUIFramework]
    parameters: List[ComponentParameter] = field(default_factory=list)
    examples: List[str] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    version: str = "1.0.0"


class BaseComponent(ABC):
    """Base class for all GUI components."""
    
    def __init__(self, metadata: ComponentMetadata):
        self.metadata = metadata
        self._code_templates: Dict[GUIFramework, str] = {}
    
    @abstractmethod
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        """Generate Python code for the component in the specified framework.
        
        Args:
            framework: The target GUI framework
            **kwargs: Component parameters
            
        Returns:
            Generated Python code as string
        """
        pass
    
    @abstractmethod
    def validate_parameters(self, **kwargs) -> Dict[str, Any]:
        """Validate and process component parameters.
        
        Args:
            **kwargs: Component parameters to validate
            
        Returns:
            Validated parameters dictionary
            
        Raises:
            ValueError: If parameters are invalid
        """
        pass
    
    def get_template(self, framework: GUIFramework) -> str:
        """Get code template for the specified framework.
        
        Args:
            framework: The target GUI framework
            
        Returns:
            Code template string
        """
        return self._code_templates.get(framework, "")
    
    def set_template(self, framework: GUIFramework, template: str) -> None:
        """Set code template for the specified framework.
        
        Args:
            framework: The target GUI framework
            template: Code template string
        """
        self._code_templates[framework] = template
    
    def get_mcp_resource_uri(self) -> str:
        """Get the MCP resource URI for this component.
        
        Returns:
            MCP resource URI (e.g., 'component://button')
        """
        return f"component://{self.metadata.name.lower()}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert component metadata to dictionary.
        
        Returns:
            Component metadata as dictionary
        """
        return {
            "name": self.metadata.name,
            "description": self.metadata.description,
            "category": self.metadata.category,
            "frameworks": [f.value for f in self.metadata.frameworks],
            "parameters": [
                {
                    "name": p.name,
                    "type": p.type,
                    "description": p.description,
                    "default": p.default,
                    "required": p.required,
                    "options": p.options
                }
                for p in self.metadata.parameters
            ],
            "examples": self.metadata.examples,
            "dependencies": self.metadata.dependencies,
            "tags": self.metadata.tags,
            "version": self.metadata.version,
            "uri": self.get_mcp_resource_uri()
        }