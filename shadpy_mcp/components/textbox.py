"""TextBox component for Shadpy MCP."""

from typing import Dict, Any
from .base import BaseComponent, ComponentMetadata, ComponentParameter, GUIFramework


class TextBoxComponent(BaseComponent):
    """TextBox component for text input supporting multiple GUI frameworks."""
    
    def __init__(self):
        metadata = ComponentMetadata(
            name="TextBox",
            description="A text input field for single or multi-line text entry",
            category="input",
            frameworks=[GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY],
            parameters=[
                ComponentParameter(
                    name="placeholder",
                    type="str",
                    description="Placeholder text shown when empty",
                    default="Enter text..."
                ),
                ComponentParameter(
                    name="width",
                    type="int",
                    description="TextBox width in pixels",
                    default=200
                ),
                ComponentParameter(
                    name="height",
                    type="int",
                    description="TextBox height in pixels",
                    default=25
                ),
                ComponentParameter(
                    name="multiline",
                    type="bool",
                    description="Whether to allow multiple lines",
                    default=False
                ),
                ComponentParameter(
                    name="readonly",
                    type="bool",
                    description="Whether the textbox is read-only",
                    default=False
                ),
                ComponentParameter(
                    name="password",
                    type="bool",
                    description="Whether to hide text (password field)",
                    default=False
                ),
                ComponentParameter(
                    name="max_length",
                    type="int",
                    description="Maximum number of characters allowed",
                    default=None
                ),
                ComponentParameter(
                    name="font_size",
                    type="int",
                    description="Font size in points",
                    default=12
                ),
                ComponentParameter(
                    name="background_color",
                    type="str",
                    description="Background color of the textbox",
                    default="#ffffff"
                ),
                ComponentParameter(
                    name="text_color",
                    type="str",
                    description="Text color",
                    default="#000000"
                ),
                ComponentParameter(
                    name="border_color",
                    type="str",
                    description="Border color",
                    default="#cccccc"
                )
            ],
            examples=[
                "Simple textbox: TextBox(placeholder='Enter your name')",
                "Multi-line textbox: TextBox(multiline=True, height=100)",
                "Password field: TextBox(password=True, placeholder='Password')",
                "Read-only textbox: TextBox(readonly=True, text='Read-only content')"
            ],
            dependencies=[],
            tags=["textbox", "input", "text", "entry", "field", "form"]
        )
        super().__init__(metadata)
        self._setup_templates()
    
    def _setup_templates(self):
        """Setup code templates for different frameworks."""
        
        # Tkinter template
        tkinter_template = '''import tkinter as tk
from tkinter import ttk

def on_text_change(event=None):
    """Text change handler."""
    content = textbox.get({get_method})
    print(f"Text changed: {content}")

# Create textbox
{widget_type} = {widget_class}(
    parent{constructor_params}
)
{widget_type}.configure(
    width={width},
    font=("Arial", {font_size}),
    bg="{background_color}",
    fg="{text_color}",
    {state_config}
)
{insert_placeholder}
{bind_events}
{widget_type}.pack(pady=5)

# Store reference
textbox = {widget_type}
'''
        
        # PyQt6 template
        pyqt6_template = '''from PyQt6.QtWidgets import {qt_widget}
from PyQt6.QtCore import pyqtSlot
from PyQt6.QtGui import QFont

class TextBoxWidget:
    def __init__(self, parent=None):
        self.textbox = {qt_widget}(parent)
        self.textbox.setFixedSize({width}, {height})
        self.textbox.setPlaceholderText("{placeholder}")
        self.textbox.setReadOnly({readonly})
        {echo_mode}
        
        # Set font
        font = QFont("Arial", {font_size})
        self.textbox.setFont(font)
        
        # Set style
        self.textbox.setStyleSheet(
            f"background-color: {background_color}; "
            f"color: {text_color}; "
            f"border: 1px solid {border_color};"
        )
        
        # Connect signals
        self.textbox.textChanged.connect(self.on_text_change)
    
    @pyqtSlot()
    def on_text_change(self):
        """Text change handler."""
        content = self.textbox.{get_text_method}()
        print(f"Text changed: {content}")
'''
        
        # Kivy template
        kivy_template = '''from kivy.uix.textinput import TextInput
from kivy.graphics import Color, Rectangle

class TextBoxWidget(TextInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hint_text = "{placeholder}"
        self.size_hint = (None, None)
        self.size = ({width}, {height})
        self.multiline = {multiline}
        self.readonly = {readonly}
        self.password = {password}
        self.font_size = {font_size}
        self.background_color = self._hex_to_rgba("{background_color}")
        self.foreground_color = self._hex_to_rgba("{text_color}")
        {max_length_config}
        
        # Bind text change event
        self.bind(text=self.on_text_change)
    
    def on_text_change(self, instance, value):
        """Text change handler."""
        print(f"Text changed: {value}")
    
    def _hex_to_rgba(self, hex_color):
        """Convert hex color to RGBA tuple."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4)) + (1.0,)
'''
        
        self.set_template(GUIFramework.TKINTER, tkinter_template)
        self.set_template(GUIFramework.PYQT6, pyqt6_template)
        self.set_template(GUIFramework.KIVY, kivy_template)
    
    def validate_parameters(self, **kwargs) -> Dict[str, Any]:
        """Validate textbox parameters."""
        validated = {}
        
        # Placeholder parameter
        placeholder = kwargs.get('placeholder', 'Enter text...')
        if not isinstance(placeholder, str):
            raise ValueError("Placeholder must be a string")
        validated['placeholder'] = placeholder
        
        # Width parameter
        width = kwargs.get('width', 200)
        if not isinstance(width, int) or width <= 0:
            raise ValueError("Width must be a positive integer")
        validated['width'] = width
        
        # Height parameter
        height = kwargs.get('height', 25)
        if not isinstance(height, int) or height <= 0:
            raise ValueError("Height must be a positive integer")
        validated['height'] = height
        
        # Multiline parameter
        multiline = kwargs.get('multiline', False)
        if not isinstance(multiline, bool):
            raise ValueError("Multiline must be a boolean")
        validated['multiline'] = multiline
        
        # Readonly parameter
        readonly = kwargs.get('readonly', False)
        if not isinstance(readonly, bool):
            raise ValueError("Readonly must be a boolean")
        validated['readonly'] = readonly
        
        # Password parameter
        password = kwargs.get('password', False)
        if not isinstance(password, bool):
            raise ValueError("Password must be a boolean")
        validated['password'] = password
        
        # Max length parameter
        max_length = kwargs.get('max_length')
        if max_length is not None:
            if not isinstance(max_length, int) or max_length <= 0:
                raise ValueError("Max length must be a positive integer")
        validated['max_length'] = max_length
        
        # Font size parameter
        font_size = kwargs.get('font_size', 12)
        if not isinstance(font_size, int) or font_size <= 0:
            raise ValueError("Font size must be a positive integer")
        validated['font_size'] = font_size
        
        # Color parameters
        for color_param in ['background_color', 'text_color', 'border_color']:
            color = kwargs.get(color_param, '#ffffff' if color_param == 'background_color' 
                              else '#000000' if color_param == 'text_color' else '#cccccc')
            if not isinstance(color, str) or not color.startswith('#'):
                raise ValueError(f"{color_param} must be a hex color string")
            validated[color_param] = color
        
        return validated
    
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        """Generate textbox code for the specified framework."""
        validated_params = self.validate_parameters(**kwargs)
        template = self.get_template(framework)
        
        if not template:
            raise ValueError(f"Framework {framework.value} not supported")
        
        # Framework-specific parameters
        if framework == GUIFramework.TKINTER:
            if validated_params['multiline']:
                validated_params.update({
                    'widget_type': 'textbox',
                    'widget_class': 'tk.Text',
                    'constructor_params': '',
                    'get_method': '"1.0", tk.END',
                    'state_config': f"state='{'disabled' if validated_params['readonly'] else 'normal'}'",
                    'insert_placeholder': f'textbox.insert("1.0", "{validated_params["placeholder"]}")',
                    'bind_events': 'textbox.bind("<KeyRelease>", on_text_change)'
                })
            else:
                show_char = '*' if validated_params['password'] else ''
                validated_params.update({
                    'widget_type': 'textbox',
                    'widget_class': 'tk.Entry',
                    'constructor_params': f', show="{show_char}"' if show_char else '',
                    'get_method': '',
                    'state_config': f"state='{'readonly' if validated_params['readonly'] else 'normal'}'",
                    'insert_placeholder': f'textbox.insert(0, "{validated_params["placeholder"]}")',
                    'bind_events': 'textbox.bind("<KeyRelease>", on_text_change)'
                })
        
        elif framework == GUIFramework.PYQT6:
            if validated_params['multiline']:
                validated_params.update({
                    'qt_widget': 'QTextEdit',
                    'get_text_method': 'toPlainText',
                    'echo_mode': ''
                })
            else:
                echo_mode = 'self.textbox.setEchoMode(QLineEdit.EchoMode.Password)' if validated_params['password'] else ''
                validated_params.update({
                    'qt_widget': 'QLineEdit',
                    'get_text_method': 'text',
                    'echo_mode': echo_mode
                })
        
        elif framework == GUIFramework.KIVY:
            max_length_config = ''
            if validated_params['max_length']:
                max_length_config = f'self.text_validate_unfocus = False\n        self.max_chars = {validated_params["max_length"]}'
            validated_params['max_length_config'] = max_length_config
        
        return template.format(**validated_params)