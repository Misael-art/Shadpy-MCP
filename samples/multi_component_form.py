#!/usr/bin/env python3
"""Multi-component form example using Shadpy MCP.

This example demonstrates how to create a complete form
using multiple GUI components together.
"""

import asyncio
import sys
from pathlib import Path

# Add the parent directory to the path to import shadpy_mcp
sys.path.insert(0, str(Path(__file__).parent.parent))

from shadpy_mcp.components.registry import registry
from shadpy_mcp.components.button import ButtonComponent
from shadpy_mcp.components.textbox import TextBoxComponent
from shadpy_mcp.components.list import ListComponent
from shadpy_mcp.components.dialog import DialogComponent
from shadpy_mcp.components.form import FormComponent
from shadpy_mcp.components.base import GUIFramework


async def create_user_registration_form():
    """Create a complete user registration form."""
    print("Creating User Registration Form")
    print("=" * 40)
    
    # Register all components
    components = [
        ButtonComponent(),
        TextBoxComponent(),
        ListComponent(),
        DialogComponent(),
        FormComponent()
    ]
    
    for component in components:
        registry.register(component)
    
    # Framework to use
    framework = GUIFramework.TKINTER
    
    print(f"\nGenerating code for {framework.value.upper()}:")
    print("-" * 50)
    
    # 1. Main form container
    print("\n# 1. Main Registration Form")
    form_component = registry.get("form")
    form_params = {
        "title": "User Registration",
        "fields": [
            {"name": "username", "type": "text", "label": "Username", "required": True},
            {"name": "email", "type": "email", "label": "Email", "required": True},
            {"name": "password", "type": "password", "label": "Password", "required": True},
            {"name": "country", "type": "select", "label": "Country", "required": True}
        ],
        "width": 400,
        "height": 500,
        "submit_button_text": "Register",
        "cancel_button_text": "Cancel",
        "show_cancel_button": True
    }
    
    form_code = form_component.generate_code(framework, **form_params)
    print(form_code)
    
    # 2. Username input field
    print("\n# 2. Username Input Field")
    textbox_component = registry.get("textbox")
    username_params = {
        "placeholder": "Enter your username",
        "width": 300,
        "height": 30,
        "max_length": 50,
        "font_size": 12
    }
    
    username_code = textbox_component.generate_code(framework, **username_params)
    print(username_code)
    
    # 3. Password input field
    print("\n# 3. Password Input Field")
    password_params = {
        "placeholder": "Enter your password",
        "width": 300,
        "height": 30,
        "password": True,
        "max_length": 100,
        "font_size": 12
    }
    
    password_code = textbox_component.generate_code(framework, **password_params)
    print(password_code)
    
    # 4. Country selection list
    print("\n# 4. Country Selection List")
    list_component = registry.get("list")
    country_params = {
        "items": ["United States", "Canada", "United Kingdom", "Germany", "France", "Japan", "Australia", "Brazil"],
        "width": 300,
        "height": 120,
        "multi_select": False,
        "show_scrollbar": True,
        "font_size": 11
    }
    
    country_code = list_component.generate_code(framework, **country_params)
    print(country_code)
    
    # 5. Submit button
    print("\n# 5. Submit Button")
    button_component = registry.get("button")
    submit_params = {
        "text": "Create Account",
        "width": 150,
        "height": 40,
        "command": "submit_registration",
        "bg_color": "#4CAF50",
        "fg_color": "white"
    }
    
    submit_code = button_component.generate_code(framework, **submit_params)
    print(submit_code)
    
    # 6. Cancel button
    print("\n# 6. Cancel Button")
    cancel_params = {
        "text": "Cancel",
        "width": 100,
        "height": 40,
        "command": "cancel_registration",
        "bg_color": "#f44336",
        "fg_color": "white"
    }
    
    cancel_code = button_component.generate_code(framework, **cancel_params)
    print(cancel_code)
    
    # 7. Success dialog
    print("\n# 7. Success Dialog")
    dialog_component = registry.get("dialog")
    success_params = {
        "title": "Registration Successful",
        "message": "Your account has been created successfully!",
        "width": 350,
        "height": 150,
        "dialog_type": "info",
        "buttons": ["OK"],
        "modal": True
    }
    
    success_code = dialog_component.generate_code(framework, **success_params)
    print(success_code)
    
    # 8. Error dialog
    print("\n# 8. Error Dialog")
    error_params = {
        "title": "Registration Error",
        "message": "Please check your input and try again.",
        "width": 350,
        "height": 150,
        "dialog_type": "error",
        "buttons": ["OK", "Retry"],
        "modal": True
    }
    
    error_code = dialog_component.generate_code(framework, **error_params)
    print(error_code)


async def create_data_viewer_app():
    """Create a data viewer application."""
    print("\n\nCreating Data Viewer Application")
    print("=" * 40)
    
    framework = GUIFramework.PYQT6
    
    print(f"\nGenerating code for {framework.value.upper()}:")
    print("-" * 50)
    
    # 1. Search textbox
    print("\n# 1. Search Input")
    textbox_component = registry.get("textbox")
    search_params = {
        "placeholder": "Search data...",
        "width": 400,
        "height": 35,
        "font_size": 14
    }
    
    search_code = textbox_component.generate_code(framework, **search_params)
    print(search_code)
    
    # 2. Data list
    print("\n# 2. Data List")
    list_component = registry.get("list")
    data_params = {
        "items": ["Item 1", "Item 2", "Item 3", "Item 4", "Item 5"],
        "width": 500,
        "height": 300,
        "multi_select": True,
        "show_scrollbar": True,
        "font_size": 12
    }
    
    data_code = list_component.generate_code(framework, **data_params)
    print(data_code)
    
    # 3. Action buttons
    print("\n# 3. Action Buttons")
    button_component = registry.get("button")
    
    # View button
    view_params = {
        "text": "View Selected",
        "width": 120,
        "height": 35,
        "command": "view_selected",
        "bg_color": "#2196F3",
        "fg_color": "white"
    }
    
    view_code = button_component.generate_code(framework, **view_params)
    print(view_code)
    
    # Delete button
    delete_params = {
        "text": "Delete Selected",
        "width": 120,
        "height": 35,
        "command": "delete_selected",
        "bg_color": "#f44336",
        "fg_color": "white"
    }
    
    delete_code = button_component.generate_code(framework, **delete_params)
    print(delete_code)
    
    # 4. Confirmation dialog
    print("\n# 4. Confirmation Dialog")
    dialog_component = registry.get("dialog")
    confirm_params = {
        "title": "Confirm Deletion",
        "message": "Are you sure you want to delete the selected items?",
        "width": 400,
        "height": 150,
        "dialog_type": "question",
        "buttons": ["Yes", "No"],
        "modal": True
    }
    
    confirm_code = dialog_component.generate_code(framework, **confirm_params)
    print(confirm_code)


async def demonstrate_component_features():
    """Demonstrate various component features."""
    print("\n\nComponent Features Demonstration")
    print("=" * 40)
    
    # Show available components
    print("\nAvailable Components:")
    print("-" * 25)
    
    components = registry.list_components()
    for component_name in components:
        component = registry.get(component_name)
        metadata = component.metadata
        print(f"- {metadata.name}: {metadata.description}")
        print(f"  Category: {metadata.category}")
        print(f"  Frameworks: {[f.value for f in metadata.frameworks]}")
        print(f"  Parameters: {len(metadata.parameters)}")
        print()
    
    # Show component search
    print("\nSearching Components:")
    print("-" * 25)
    
    # Search by category
    input_components = registry.list_by_category("input")
    print(f"Input components: {input_components}")
    
    # Search by framework
    tkinter_components = registry.list_by_framework(GUIFramework.TKINTER)
    print(f"Tkinter components: {tkinter_components}")
    
    # Search by name pattern
    search_results = registry.search("button")
    print(f"Components matching 'button': {search_results}")
    
    # Show parameter validation examples
    print("\nParameter Validation Examples:")
    print("-" * 35)
    
    button_component = registry.get("button")
    
    # Valid parameters
    try:
        valid_params = button_component.validate_parameters(
            text="Test Button",
            width=100,
            height=50,
            enabled=True
        )
        print(f"✓ Valid parameters: {valid_params}")
    except Exception as e:
        print(f"✗ Validation error: {e}")
    
    # Invalid parameters
    try:
        invalid_params = button_component.validate_parameters(
            text="",  # Empty text
            width=-10,  # Negative width
            height=0  # Zero height
        )
        print(f"✓ Invalid parameters validated: {invalid_params}")
    except Exception as e:
        print(f"✗ Expected validation error: {e}")


async def main():
    """Main example function."""
    print("Shadpy MCP - Multi-Component Examples")
    print("=" * 50)
    
    # Run all examples
    await create_user_registration_form()
    await create_data_viewer_app()
    await demonstrate_component_features()
    
    print("\n\nAll examples completed successfully!")
    print("You can now use these generated code snippets in your applications.")


if __name__ == "__main__":
    asyncio.run(main())