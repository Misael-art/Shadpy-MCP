"""Button component for Shadpy MCP."""

from typing import Dict, Any
from .base import BaseComponent, ComponentMetadata, ComponentParameter, GUIFramework


class ButtonComponent(BaseComponent):
    """Button component supporting multiple GUI frameworks."""
    
    def __init__(self):
        metadata = ComponentMetadata(
            name="Button",
            description="A clickable button widget that can trigger actions",
            category="input",
            frameworks=[GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY],
            parameters=[
                ComponentParameter(
                    name="text",
                    type="str",
                    description="Text displayed on the button",
                    default="Click me",
                    required=True
                ),
                ComponentParameter(
                    name="width",
                    type="int",
                    description="Button width in pixels",
                    default=100
                ),
                ComponentParameter(
                    name="height",
                    type="int",
                    description="Button height in pixels",
                    default=30
                ),
                ComponentParameter(
                    name="command",
                    type="str",
                    description="Function name to call when button is clicked",
                    default="on_button_click"
                ),
                ComponentParameter(
                    name="enabled",
                    type="bool",
                    description="Whether the button is enabled",
                    default=True
                ),
                ComponentParameter(
                    name="background_color",
                    type="str",
                    description="Background color of the button",
                    default="#f0f0f0"
                ),
                ComponentParameter(
                    name="text_color",
                    type="str",
                    description="Text color of the button",
                    default="#000000"
                )
            ],
            examples=[
                "Simple button: Button(text='Save', command='save_file')",
                "Styled button: Button(text='Delete', background_color='#ff4444', text_color='white')",
                "Disabled button: Button(text='Loading...', enabled=False)"
            ],
            dependencies=[],
            tags=["button", "click", "action", "input", "widget"]
        )
        super().__init__(metadata)
        self._setup_templates()
    
    def _setup_templates(self):
        """Setup code templates for different frameworks."""
        
        # Tkinter template
        tkinter_template = '''import tkinter as tk
from tkinter import ttk

def {command}():
    """Button click handler."""
    print("Button clicked: {text}")

# Create button
button = tk.Button(
    parent,
    text="{text}",
    command={command},
    width={width},
    height={height},
    state="{'normal' if enabled else 'disabled'}",
    bg="{background_color}",
    fg="{text_color}"
)
button.pack(pady=5)
'''
        
        # PyQt6 template
        pyqt6_template = '''from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import pyqtSlot

class ButtonWidget:
    def __init__(self, parent=None):
        self.button = QPushButton("{text}", parent)
        self.button.setFixedSize({width}, {height})
        self.button.setEnabled({enabled})
        self.button.setStyleSheet(
            f"background-color: {background_color}; color: {text_color};"
        )
        self.button.clicked.connect(self.{command})
    
    @pyqtSlot()
    def {command}(self):
        """Button click handler."""
        print("Button clicked: {text}")
'''
        
        # Kivy template
        kivy_template = '''from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle

class ButtonWidget(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text = "{text}"
        self.size_hint = (None, None)
        self.size = ({width}, {height})
        self.disabled = {not_enabled}
        self.background_color = self._hex_to_rgba("{background_color}")
        self.color = self._hex_to_rgba("{text_color}")
        self.bind(on_press=self.{command})
    
    def {command}(self, instance):
        """Button click handler."""
        print(f"Button clicked: {self.text}")
    
    def _hex_to_rgba(self, hex_color):
        """Convert hex color to RGBA tuple."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4)) + (1.0,)
'''
        
        self.set_template(GUIFramework.TKINTER, tkinter_template)
        self.set_template(GUIFramework.PYQT6, pyqt6_template)
        self.set_template(GUIFramework.KIVY, kivy_template)
    
    def validate_parameters(self, **kwargs) -> Dict[str, Any]:
        """Validate button parameters."""
        validated = {}
        
        # Text parameter (required)
        text = kwargs.get('text', 'Click me')
        if not isinstance(text, str):
            raise ValueError("Text must be a string")
        validated['text'] = text
        
        # Width parameter
        width = kwargs.get('width', 100)
        if not isinstance(width, int) or width <= 0:
            raise ValueError("Width must be a positive integer")
        validated['width'] = width
        
        # Height parameter
        height = kwargs.get('height', 30)
        if not isinstance(height, int) or height <= 0:
            raise ValueError("Height must be a positive integer")
        validated['height'] = height
        
        # Command parameter
        command = kwargs.get('command', 'on_button_click')
        if not isinstance(command, str) or not command.isidentifier():
            raise ValueError("Command must be a valid Python identifier")
        validated['command'] = command
        
        # Enabled parameter
        enabled = kwargs.get('enabled', True)
        if not isinstance(enabled, bool):
            raise ValueError("Enabled must be a boolean")
        validated['enabled'] = enabled
        validated['not_enabled'] = not enabled
        
        # Background color parameter
        background_color = kwargs.get('background_color', '#f0f0f0')
        if not isinstance(background_color, str) or not background_color.startswith('#'):
            raise ValueError("Background color must be a hex color string")
        validated['background_color'] = background_color
        
        # Text color parameter
        text_color = kwargs.get('text_color', '#000000')
        if not isinstance(text_color, str) or not text_color.startswith('#'):
            raise ValueError("Text color must be a hex color string")
        validated['text_color'] = text_color
        
        return validated
    
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        """Generate button code for the specified framework."""
        validated_params = self.validate_parameters(**kwargs)
        template = self.get_template(framework)
        
        if not template:
            raise ValueError(f"Framework {framework.value} not supported")
        
        return template.format(**validated_params)