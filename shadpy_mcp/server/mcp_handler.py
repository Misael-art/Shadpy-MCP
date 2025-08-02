"""MCP handler for processing component requests."""

from typing import Dict, Any
import logging

from ..components.registry import registry
from ..components.base import GUIFramework
from .routes import GenerateCodeResponse

logger = logging.getLogger(__name__)


class MCPHandler:
    """Handler for MCP operations."""
    
    def __init__(self):
        self.logger = logger
    
    async def generate_code(
        self, 
        component_name: str, 
        framework: str, 
        parameters: Dict[str, Any]
    ) -> GenerateCodeResponse:
        """Generate code for a component.
        
        Args:
            component_name: Name of the component
            framework: Target GUI framework
            parameters: Component parameters
            
        Returns:
            GenerateCodeResponse with generated code
            
        Raises:
            ValueError: If component or framework is invalid
        """
        self.logger.info(
            f"Generating code for component: {component_name}, "
            f"framework: {framework}, parameters: {parameters}"
        )
        
        # Get component
        component = registry.get(component_name.lower())
        if not component:
            available_components = registry.list_components()
            raise ValueError(
                f"Component '{component_name}' not found. "
                f"Available components: {available_components}"
            )
        
        # Validate framework
        try:
            gui_framework = GUIFramework(framework.lower())
        except ValueError:
            valid_frameworks = [f.value for f in GUIFramework]
            raise ValueError(
                f"Invalid framework '{framework}'. "
                f"Valid frameworks: {valid_frameworks}"
            )
        
        # Check if component supports the framework
        if gui_framework not in component.metadata.frameworks:
            supported_frameworks = [f.value for f in component.metadata.frameworks]
            raise ValueError(
                f"Component '{component_name}' does not support framework '{framework}'. "
                f"Supported frameworks: {supported_frameworks}"
            )
        
        try:
            # Generate code
            generated_code = component.generate_code(gui_framework, **parameters)
            
            # Validate parameters (this also returns the validated parameters)
            validated_parameters = component.validate_parameters(**parameters)
            
            self.logger.info(
                f"Successfully generated code for {component_name} "
                f"({len(generated_code)} characters)"
            )
            
            return GenerateCodeResponse(
                code=generated_code,
                component=component.metadata.name,
                framework=framework,
                parameters=validated_parameters
            )
            
        except Exception as e:
            self.logger.error(
                f"Error generating code for {component_name}: {str(e)}"
            )
            raise ValueError(f"Code generation failed: {str(e)}")
    
    async def validate_parameters(
        self, 
        component_name: str, 
        parameters: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Validate parameters for a component.
        
        Args:
            component_name: Name of the component
            parameters: Parameters to validate
            
        Returns:
            Dictionary with validation results
            
        Raises:
            ValueError: If component is not found or parameters are invalid
        """
        self.logger.info(
            f"Validating parameters for component: {component_name}, "
            f"parameters: {parameters}"
        )
        
        # Get component
        component = registry.get(component_name.lower())
        if not component:
            available_components = registry.list_components()
            raise ValueError(
                f"Component '{component_name}' not found. "
                f"Available components: {available_components}"
            )
        
        try:
            # Validate parameters
            validated_parameters = component.validate_parameters(**parameters)
            
            self.logger.info(
                f"Successfully validated parameters for {component_name}"
            )
            
            return {
                "valid": True,
                "component": component.metadata.name,
                "validated_parameters": validated_parameters,
                "parameter_info": [
                    {
                        "name": param.name,
                        "type": param.type,
                        "description": param.description,
                        "required": param.required,
                        "default": param.default,
                        "options": param.options
                    }
                    for param in component.metadata.parameters
                ]
            }
            
        except Exception as e:
            self.logger.error(
                f"Parameter validation failed for {component_name}: {str(e)}"
            )
            
            return {
                "valid": False,
                "component": component.metadata.name,
                "error": str(e),
                "parameter_info": [
                    {
                        "name": param.name,
                        "type": param.type,
                        "description": param.description,
                        "required": param.required,
                        "default": param.default,
                        "options": param.options
                    }
                    for param in component.metadata.parameters
                ]
            }
    
    async def get_component_schema(self, component_name: str) -> Dict[str, Any]:
        """Get JSON schema for a component's parameters.
        
        Args:
            component_name: Name of the component
            
        Returns:
            JSON schema for the component's parameters
            
        Raises:
            ValueError: If component is not found
        """
        component = registry.get(component_name.lower())
        if not component:
            available_components = registry.list_components()
            raise ValueError(
                f"Component '{component_name}' not found. "
                f"Available components: {available_components}"
            )
        
        # Build JSON schema
        properties = {}
        required = []
        
        for param in component.metadata.parameters:
            prop_schema = {
                "type": self._map_type_to_json_schema(param.type),
                "description": param.description
            }
            
            if param.default is not None:
                prop_schema["default"] = param.default
            
            if param.options:
                prop_schema["enum"] = param.options
            
            properties[param.name] = prop_schema
            
            if param.required:
                required.append(param.name)
        
        schema = {
            "type": "object",
            "properties": properties,
            "required": required,
            "additionalProperties": False,
            "title": f"{component.metadata.name} Parameters",
            "description": component.metadata.description
        }
        
        return schema
    
    def _map_type_to_json_schema(self, param_type: str) -> str:
        """Map parameter type to JSON schema type.
        
        Args:
            param_type: Parameter type string
            
        Returns:
            JSON schema type string
        """
        type_mapping = {
            "str": "string",
            "int": "integer",
            "float": "number",
            "bool": "boolean",
            "list": "array",
            "dict": "object"
        }
        
        return type_mapping.get(param_type, "string")
    
    async def get_component_examples(self, component_name: str) -> Dict[str, Any]:
        """Get usage examples for a component.
        
        Args:
            component_name: Name of the component
            
        Returns:
            Dictionary with component examples
            
        Raises:
            ValueError: If component is not found
        """
        component = registry.get(component_name.lower())
        if not component:
            available_components = registry.list_components()
            raise ValueError(
                f"Component '{component_name}' not found. "
                f"Available components: {available_components}"
            )
        
        return {
            "component": component.metadata.name,
            "description": component.metadata.description,
            "examples": component.metadata.examples,
            "frameworks": [f.value for f in component.metadata.frameworks],
            "category": component.metadata.category,
            "tags": component.metadata.tags
        }