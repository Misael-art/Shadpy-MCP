#!/usr/bin/env python3
"""MCP API usage example using Shadpy MCP server.

This example demonstrates how to interact with the Shadpy MCP server
via HTTP API calls to generate GUI components.
"""

import asyncio
import aiohttp
import json
from typing import Dict, Any, List


class ShadpyMCPClient:
    """Client for interacting with Shadpy MCP server."""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url.rstrip('/')
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def get_server_info(self) -> Dict[str, Any]:
        """Get server information."""
        async with self.session.get(f"{self.base_url}/") as response:
            return await response.json()
    
    async def health_check(self) -> Dict[str, Any]:
        """Check server health."""
        async with self.session.get(f"{self.base_url}/health") as response:
            return await response.json()
    
    async def list_resources(self, category: str = None, framework: str = None, 
                           search: str = None) -> Dict[str, Any]:
        """List available MCP resources."""
        params = {}
        if category:
            params['category'] = category
        if framework:
            params['framework'] = framework
        if search:
            params['search'] = search
        
        async with self.session.get(f"{self.base_url}/mcp/resources", params=params) as response:
            return await response.json()
    
    async def get_component_details(self, component_name: str) -> Dict[str, Any]:
        """Get detailed information about a component."""
        async with self.session.get(f"{self.base_url}/mcp/resources/{component_name}") as response:
            return await response.json()
    
    async def list_tools(self) -> Dict[str, Any]:
        """List available MCP tools."""
        async with self.session.get(f"{self.base_url}/mcp/tools") as response:
            return await response.json()
    
    async def generate_code(self, component_name: str, framework: str, 
                          parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Generate code for a component."""
        payload = {
            "component_name": component_name,
            "framework": framework,
            "parameters": parameters
        }
        
        async with self.session.post(f"{self.base_url}/mcp/generate", 
                                    json=payload) as response:
            return await response.json()
    
    async def validate_parameters(self, component_name: str, 
                                parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Validate component parameters."""
        payload = {
            "component_name": component_name,
            "parameters": parameters
        }
        
        async with self.session.post(f"{self.base_url}/mcp/validate", 
                                    json=payload) as response:
            return await response.json()
    
    async def list_categories(self) -> List[str]:
        """List available component categories."""
        async with self.session.get(f"{self.base_url}/mcp/categories") as response:
            data = await response.json()
            return data.get('categories', [])
    
    async def list_frameworks(self) -> List[str]:
        """List supported GUI frameworks."""
        async with self.session.get(f"{self.base_url}/mcp/frameworks") as response:
            data = await response.json()
            return data.get('frameworks', [])
    
    async def search_components(self, query: str) -> Dict[str, Any]:
        """Search components by query."""
        params = {'q': query}
        async with self.session.get(f"{self.base_url}/mcp/search", params=params) as response:
            return await response.json()


async def demonstrate_server_info():
    """Demonstrate server information endpoints."""
    print("SERVER INFORMATION")
    print("=" * 50)
    
    async with ShadpyMCPClient() as client:
        try:
            # Server info
            print("\n1. Server Information:")
            print("-" * 30)
            server_info = await client.get_server_info()
            print(json.dumps(server_info, indent=2))
            
            # Health check
            print("\n2. Health Check:")
            print("-" * 30)
            health = await client.health_check()
            print(json.dumps(health, indent=2))
            
            # Available categories
            print("\n3. Available Categories:")
            print("-" * 30)
            categories = await client.list_categories()
            for category in categories:
                print(f"- {category}")
            
            # Supported frameworks
            print("\n4. Supported Frameworks:")
            print("-" * 30)
            frameworks = await client.list_frameworks()
            for framework in frameworks:
                print(f"- {framework}")
            
            # Available tools
            print("\n5. Available Tools:")
            print("-" * 30)
            tools = await client.list_tools()
            print(json.dumps(tools, indent=2))
            
        except aiohttp.ClientError as e:
            print(f"Connection error: {e}")
            print("Make sure the Shadpy MCP server is running on http://localhost:8000")
        except Exception as e:
            print(f"Error: {e}")


async def demonstrate_component_discovery():
    """Demonstrate component discovery and exploration."""
    print("\n\nCOMPONENT DISCOVERY")
    print("=" * 50)
    
    async with ShadpyMCPClient() as client:
        try:
            # List all resources
            print("\n1. All Available Components:")
            print("-" * 35)
            all_resources = await client.list_resources()
            for resource in all_resources.get('resources', []):
                print(f"- {resource['uri']}: {resource['name']}")
                print(f"  Description: {resource['description']}")
                print(f"  Category: {resource.get('category', 'N/A')}")
                print()
            
            # Filter by category
            print("\n2. Input Components:")
            print("-" * 25)
            input_resources = await client.list_resources(category="input")
            for resource in input_resources.get('resources', []):
                print(f"- {resource['name']}: {resource['description']}")
            
            # Filter by framework
            print("\n3. Tkinter Components:")
            print("-" * 25)
            tkinter_resources = await client.list_resources(framework="tkinter")
            for resource in tkinter_resources.get('resources', []):
                print(f"- {resource['name']}: {resource['description']}")
            
            # Search components
            print("\n4. Search Results for 'button':")
            print("-" * 35)
            search_results = await client.search_components("button")
            for component in search_results.get('components', []):
                print(f"- {component}")
            
        except Exception as e:
            print(f"Error: {e}")


async def demonstrate_component_details():
    """Demonstrate getting detailed component information."""
    print("\n\nCOMPONENT DETAILS")
    print("=" * 50)
    
    async with ShadpyMCPClient() as client:
        try:
            # Get button component details
            print("\n1. Button Component Details:")
            print("-" * 35)
            button_details = await client.get_component_details("button")
            print(json.dumps(button_details, indent=2))
            
            # Get textbox component details
            print("\n2. TextBox Component Details:")
            print("-" * 35)
            textbox_details = await client.get_component_details("textbox")
            print(f"Name: {textbox_details['name']}")
            print(f"Description: {textbox_details['description']}")
            print(f"Category: {textbox_details['category']}")
            print(f"Frameworks: {textbox_details['frameworks']}")
            print("Parameters:")
            for param in textbox_details['parameters']:
                print(f"  - {param['name']} ({param['type']}): {param['description']}")
                if param.get('required'):
                    print(f"    Required: Yes")
                if param.get('default') is not None:
                    print(f"    Default: {param['default']}")
            
        except Exception as e:
            print(f"Error: {e}")


async def demonstrate_parameter_validation():
    """Demonstrate parameter validation."""
    print("\n\nPARAMETER VALIDATION")
    print("=" * 50)
    
    async with ShadpyMCPClient() as client:
        try:
            # Valid parameters
            print("\n1. Valid Button Parameters:")
            print("-" * 35)
            valid_params = {
                "text": "Click Me!",
                "width": 150,
                "height": 40,
                "enabled": True,
                "bg_color": "#4CAF50"
            }
            
            validation_result = await client.validate_parameters("button", valid_params)
            print(f"Valid: {validation_result['valid']}")
            if validation_result['valid']:
                print("Validated parameters:")
                for key, value in validation_result['validated_parameters'].items():
                    print(f"  {key}: {value}")
            
            # Invalid parameters
            print("\n2. Invalid Button Parameters:")
            print("-" * 35)
            invalid_params = {
                "text": "",  # Empty text
                "width": -50,  # Negative width
                "height": 0,  # Zero height
                "bg_color": "invalid_color"  # Invalid color
            }
            
            validation_result = await client.validate_parameters("button", invalid_params)
            print(f"Valid: {validation_result['valid']}")
            if not validation_result['valid']:
                print(f"Error: {validation_result['error']}")
            
        except Exception as e:
            print(f"Error: {e}")


async def demonstrate_code_generation():
    """Demonstrate code generation for different frameworks."""
    print("\n\nCODE GENERATION")
    print("=" * 50)
    
    async with ShadpyMCPClient() as client:
        try:
            # Generate Tkinter button
            print("\n1. Tkinter Button Code:")
            print("-" * 30)
            tkinter_params = {
                "text": "Save File",
                "width": 120,
                "height": 35,
                "command": "save_file",
                "bg_color": "#2196F3",
                "fg_color": "white"
            }
            
            tkinter_result = await client.generate_code("button", "tkinter", tkinter_params)
            print(f"Component: {tkinter_result['component']}")
            print(f"Framework: {tkinter_result['framework']}")
            print("Generated Code:")
            print(tkinter_result['code'])
            
            # Generate PyQt6 textbox
            print("\n2. PyQt6 TextBox Code:")
            print("-" * 30)
            pyqt_params = {
                "placeholder": "Enter your name...",
                "width": 250,
                "height": 30,
                "font_size": 12,
                "max_length": 50
            }
            
            pyqt_result = await client.generate_code("textbox", "pyqt6", pyqt_params)
            print(f"Component: {pyqt_result['component']}")
            print(f"Framework: {pyqt_result['framework']}")
            print("Generated Code:")
            print(pyqt_result['code'])
            
            # Generate Kivy list
            print("\n3. Kivy List Code:")
            print("-" * 25)
            kivy_params = {
                "items": ["Item 1", "Item 2", "Item 3", "Item 4"],
                "width": 300,
                "height": 200,
                "multi_select": True,
                "show_scrollbar": True,
                "font_size": 14
            }
            
            kivy_result = await client.generate_code("list", "kivy", kivy_params)
            print(f"Component: {kivy_result['component']}")
            print(f"Framework: {kivy_result['framework']}")
            print("Generated Code:")
            print(kivy_result['code'])
            
        except Exception as e:
            print(f"Error: {e}")


async def demonstrate_complete_workflow():
    """Demonstrate a complete workflow from discovery to code generation."""
    print("\n\nCOMPLETE WORKFLOW EXAMPLE")
    print("=" * 50)
    
    async with ShadpyMCPClient() as client:
        try:
            print("\nWorkflow: Creating a Login Form")
            print("-" * 40)
            
            # Step 1: Discover available components
            print("\n1. Discovering input components...")
            input_components = await client.list_resources(category="input")
            available_components = [r['name'] for r in input_components.get('resources', [])]
            print(f"Available input components: {available_components}")
            
            # Step 2: Get component details
            print("\n2. Getting textbox component details...")
            textbox_details = await client.get_component_details("textbox")
            print(f"TextBox supports frameworks: {textbox_details['frameworks']}")
            
            # Step 3: Validate parameters
            print("\n3. Validating username field parameters...")
            username_params = {
                "placeholder": "Username",
                "width": 200,
                "height": 30,
                "font_size": 12
            }
            
            validation = await client.validate_parameters("textbox", username_params)
            print(f"Parameters valid: {validation['valid']}")
            
            # Step 4: Generate code for username field
            print("\n4. Generating username field code...")
            username_code = await client.generate_code("textbox", "tkinter", username_params)
            print("Username field code generated successfully!")
            
            # Step 5: Generate code for password field
            print("\n5. Generating password field code...")
            password_params = {
                "placeholder": "Password",
                "width": 200,
                "height": 30,
                "password": True,
                "font_size": 12
            }
            
            password_code = await client.generate_code("textbox", "tkinter", password_params)
            print("Password field code generated successfully!")
            
            # Step 6: Generate login button
            print("\n6. Generating login button code...")
            button_params = {
                "text": "Login",
                "width": 100,
                "height": 35,
                "command": "login",
                "bg_color": "#4CAF50",
                "fg_color": "white"
            }
            
            button_code = await client.generate_code("button", "tkinter", button_params)
            print("Login button code generated successfully!")
            
            # Step 7: Display complete form code
            print("\n7. Complete Login Form Code:")
            print("-" * 35)
            print("""
import tkinter as tk
from tkinter import ttk, messagebox

class LoginForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Form")
        self.root.geometry("300x200")
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Login", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))
""")
            
            print("        # Username field")
            print(f"        {username_code['code'].replace(chr(10), chr(10) + '        ')}")
            print("        username_entry.pack(pady=5)")
            
            print("\n        # Password field")
            print(f"        {password_code['code'].replace(chr(10), chr(10) + '        ')}")
            print("        password_entry.pack(pady=5)")
            
            print("\n        # Login button")
            print(f"        {button_code['code'].replace(chr(10), chr(10) + '        ')}")
            print("        login_button.pack(pady=20)")
            
            print("""
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username and password:
            messagebox.showinfo("Success", f"Welcome, {username}!")
        else:
            messagebox.showerror("Error", "Please enter both username and password")

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginForm(root)
    root.mainloop()
""")
            
            print("\nWorkflow completed successfully!")
            
        except Exception as e:
            print(f"Error in workflow: {e}")


async def main():
    """Main example function."""
    print("Shadpy MCP - API Usage Examples")
    print("=" * 60)
    print("\nNote: Make sure the Shadpy MCP server is running on http://localhost:8000")
    print("You can start it with: python -m shadpy_mcp.server.app")
    
    # Run all demonstrations
    await demonstrate_server_info()
    await demonstrate_component_discovery()
    await demonstrate_component_details()
    await demonstrate_parameter_validation()
    await demonstrate_code_generation()
    await demonstrate_complete_workflow()
    
    print("\n\nAll API examples completed!")
    print("You can now integrate these API calls into your own applications.")


if __name__ == "__main__":
    asyncio.run(main())