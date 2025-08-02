"""MCP routes for Shadpy MCP server."""

from fastapi import FastAPI, HTTPException, Query
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from ..components.registry import registry
from ..components.base import GUIFramework
from .mcp_handler import MCPHandler


class MCPResource(BaseModel):
    """MCP Resource model."""
    uri: str = Field(..., description="Resource URI")
    name: str = Field(..., description="Resource name")
    description: str = Field(..., description="Resource description")
    mimeType: str = Field(default="application/json", description="MIME type")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


class MCPResourceList(BaseModel):
    """MCP Resource list response."""
    resources: List[MCPResource] = Field(..., description="List of available resources")


class MCPTool(BaseModel):
    """MCP Tool model."""
    name: str = Field(..., description="Tool name")
    description: str = Field(..., description="Tool description")
    inputSchema: Dict[str, Any] = Field(..., description="JSON schema for tool input")


class MCPToolList(BaseModel):
    """MCP Tool list response."""
    tools: List[MCPTool] = Field(..., description="List of available tools")


class GenerateCodeRequest(BaseModel):
    """Request model for code generation."""
    component: str = Field(..., description="Component name")
    framework: str = Field(..., description="Target GUI framework")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Component parameters")


class GenerateCodeResponse(BaseModel):
    """Response model for code generation."""
    code: str = Field(..., description="Generated Python code")
    component: str = Field(..., description="Component name")
    framework: str = Field(..., description="Target framework")
    parameters: Dict[str, Any] = Field(..., description="Used parameters")


class ComponentDetailResponse(BaseModel):
    """Response model for component details."""
    name: str
    description: str
    category: str
    frameworks: List[str]
    parameters: List[Dict[str, Any]]
    examples: List[str]
    dependencies: List[str]
    tags: List[str]
    version: str
    uri: str


def setup_routes(app: FastAPI):
    """Setup MCP routes for the FastAPI application."""
    
    mcp_handler = MCPHandler()
    
    @app.get("/mcp/resources", response_model=MCPResourceList)
    async def list_resources(
        category: Optional[str] = Query(None, description="Filter by category"),
        framework: Optional[str] = Query(None, description="Filter by framework"),
        search: Optional[str] = Query(None, description="Search query")
    ):
        """List all available MCP resources (components)."""
        try:
            components = registry.list_components()
            
            # Apply filters
            if category:
                components = [
                    name for name in components 
                    if registry.get(name) and registry.get(name).metadata.category == category
                ]
            
            if framework:
                try:
                    fw = GUIFramework(framework.lower())
                    components = registry.list_by_framework(fw)
                except ValueError:
                    raise HTTPException(
                        status_code=400, 
                        detail=f"Invalid framework: {framework}. Valid options: {[f.value for f in GUIFramework]}"
                    )
            
            if search:
                components = registry.search(search)
            
            # Build resource list
            resources = []
            for component_name in components:
                component = registry.get(component_name)
                if component:
                    resource = MCPResource(
                        uri=component.get_mcp_resource_uri(),
                        name=component.metadata.name,
                        description=component.metadata.description,
                        metadata={
                            "category": component.metadata.category,
                            "frameworks": [f.value for f in component.metadata.frameworks],
                            "tags": component.metadata.tags,
                            "version": component.metadata.version
                        }
                    )
                    resources.append(resource)
            
            return MCPResourceList(resources=resources)
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get("/mcp/resources/{component_name}", response_model=ComponentDetailResponse)
    async def get_resource_detail(component_name: str):
        """Get detailed information about a specific component."""
        component = registry.get(component_name.lower())
        if not component:
            raise HTTPException(
                status_code=404, 
                detail=f"Component '{component_name}' not found"
            )
        
        return ComponentDetailResponse(**component.to_dict())
    
    @app.get("/mcp/tools", response_model=MCPToolList)
    async def list_tools():
        """List all available MCP tools."""
        tools = [
            MCPTool(
                name="generate_code",
                description="Generate Python code for a GUI component",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "component": {
                            "type": "string",
                            "description": "Name of the component to generate code for",
                            "enum": registry.list_components()
                        },
                        "framework": {
                            "type": "string",
                            "description": "Target GUI framework",
                            "enum": [f.value for f in GUIFramework]
                        },
                        "parameters": {
                            "type": "object",
                            "description": "Component-specific parameters",
                            "additionalProperties": True
                        }
                    },
                    "required": ["component", "framework"]
                }
            ),
            MCPTool(
                name="validate_parameters",
                description="Validate parameters for a component",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "component": {
                            "type": "string",
                            "description": "Name of the component",
                            "enum": registry.list_components()
                        },
                        "parameters": {
                            "type": "object",
                            "description": "Parameters to validate",
                            "additionalProperties": True
                        }
                    },
                    "required": ["component", "parameters"]
                }
            )
        ]
        
        return MCPToolList(tools=tools)
    
    @app.post("/mcp/tools/generate_code", response_model=GenerateCodeResponse)
    async def generate_code(request: GenerateCodeRequest):
        """Generate Python code for a component."""
        try:
            return await mcp_handler.generate_code(
                request.component,
                request.framework,
                request.parameters
            )
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/mcp/tools/validate_parameters")
    async def validate_parameters(
        component: str,
        parameters: Dict[str, Any]
    ):
        """Validate parameters for a component."""
        try:
            return await mcp_handler.validate_parameters(component, parameters)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get("/mcp/categories")
    async def list_categories():
        """List all available component categories."""
        return {
            "categories": registry.list_categories()
        }
    
    @app.get("/mcp/frameworks")
    async def list_frameworks():
        """List all supported GUI frameworks."""
        return {
            "frameworks": [{
                "name": framework.value,
                "display_name": framework.value.title(),
                "components_count": len(registry.list_by_framework(framework))
            } for framework in GUIFramework]
        }
    
    @app.get("/mcp/search")
    async def search_components(q: str = Query(..., description="Search query")):
        """Search components by name, description, or tags."""
        results = registry.search(q)
        components = []
        
        for component_name in results:
            component = registry.get(component_name)
            if component:
                components.append({
                    "name": component.metadata.name,
                    "description": component.metadata.description,
                    "category": component.metadata.category,
                    "uri": component.get_mcp_resource_uri(),
                    "tags": component.metadata.tags
                })
        
        return {
            "query": q,
            "results_count": len(components),
            "components": components
        }