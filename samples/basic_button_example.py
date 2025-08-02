#!/usr/bin/env python3
"""Basic button component example using Shadpy MCP.

This example demonstrates how to use the button component
with different GUI frameworks.
"""

import asyncio
import sys
from pathlib import Path

# Add the parent directory to the path to import shadpy_mcp
sys.path.insert(0, str(Path(__file__).parent.parent))

from shadpy_mcp.components.registry import registry
from shadpy_mcp.components.button import ButtonComponent
from shadpy_mcp.components.base import GUIFramework


async def main():
    """Main example function."""
    print("Shadpy MCP - Basic Button Example")
    print("=" * 40)
    
    # Register the button component
    button_component = ButtonComponent()
    registry.register(button_component)
    
    # Example 1: Simple Tkinter button
    print("\n1. Simple Tkinter Button:")
    print("-" * 30)
    
    tkinter_params = {
        "text": "Click Me!",
        "width": 200,
        "height": 50,
        "command": "on_button_click",
        "bg_color": "#4CAF50",
        "fg_color": "white"
    }
    
    try:
        tkinter_code = button_component.generate_code(
            GUIFramework.TKINTER, 
            **tkinter_params
        )
        print(tkinter_code)
    except Exception as e:
        print(f"Error generating Tkinter code: {e}")
    
    # Example 2: PyQt6 button with custom styling
    print("\n2. Styled PyQt6 Button:")
    print("-" * 30)
    
    pyqt_params = {
        "text": "Submit Form",
        "width": 150,
        "height": 40,
        "command": "submit_form",
        "enabled": True,
        "bg_color": "#2196F3",
        "fg_color": "white"
    }
    
    try:
        pyqt_code = button_component.generate_code(
            GUIFramework.PYQT6, 
            **pyqt_params
        )
        print(pyqt_code)
    except Exception as e:
        print(f"Error generating PyQt6 code: {e}")
    
    # Example 3: Kivy button
    print("\n3. Kivy Button:")
    print("-" * 30)
    
    kivy_params = {
        "text": "Touch Me",
        "width": 180,
        "height": 60,
        "command": "on_touch",
        "bg_color": "#FF5722",
        "fg_color": "white"
    }
    
    try:
        kivy_code = button_component.generate_code(
            GUIFramework.KIVY, 
            **kivy_params
        )
        print(kivy_code)
    except Exception as e:
        print(f"Error generating Kivy code: {e}")
    
    # Example 4: Parameter validation
    print("\n4. Parameter Validation:")
    print("-" * 30)
    
    # Valid parameters
    valid_params = {
        "text": "Valid Button",
        "width": 100,
        "height": 30
    }
    
    try:
        validated = button_component.validate_parameters(**valid_params)
        print(f"Valid parameters: {validated}")
    except Exception as e:
        print(f"Validation error: {e}")
    
    # Invalid parameters
    invalid_params = {
        "text": "Invalid Button",
        "width": -50,  # Invalid negative width
        "height": 30
    }
    
    try:
        validated = button_component.validate_parameters(**invalid_params)
        print(f"Invalid parameters validated: {validated}")
    except Exception as e:
        print(f"Expected validation error: {e}")
    
    # Example 5: Component metadata
    print("\n5. Component Metadata:")
    print("-" * 30)
    
    metadata = button_component.metadata
    print(f"Name: {metadata.name}")
    print(f"Description: {metadata.description}")
    print(f"Category: {metadata.category}")
    print(f"Supported frameworks: {[f.value for f in metadata.frameworks]}")
    print(f"Tags: {metadata.tags}")
    
    # Example 6: Available parameters
    print("\n6. Available Parameters:")
    print("-" * 30)
    
    for param in metadata.parameters:
        print(f"- {param.name} ({param.type}): {param.description}")
        if param.required:
            print(f"  Required: Yes")
        if param.default is not None:
            print(f"  Default: {param.default}")
        if param.options:
            print(f"  Options: {param.options}")
        print()
    
    print("\nExample completed successfully!")


if __name__ == "__main__":
    asyncio.run(main())