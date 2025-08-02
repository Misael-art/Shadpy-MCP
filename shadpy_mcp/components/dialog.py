"""Dialog component for Shadpy MCP."""

from typing import Dict, Any
from .base import BaseComponent, ComponentMetadata, ComponentParameter, GUIFramework


class DialogComponent(BaseComponent):
    """Dialog component for modal windows supporting multiple GUI frameworks."""
    
    def __init__(self):
        metadata = ComponentMetadata(
            name="Dialog",
            description="A modal dialog window for user interaction",
            category="container",
            frameworks=[GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY],
            parameters=[
                ComponentParameter(
                    name="title",
                    type="str",
                    description="Dialog window title",
                    default="Dialog",
                    required=True
                ),
                ComponentParameter(
                    name="message",
                    type="str",
                    description="Main message or content to display",
                    default="This is a dialog message."
                ),
                ComponentParameter(
                    name="width",
                    type="int",
                    description="Dialog width in pixels",
                    default=400
                ),
                ComponentParameter(
                    name="height",
                    type="int",
                    description="Dialog height in pixels",
                    default=200
                ),
                ComponentParameter(
                    name="dialog_type",
                    type="str",
                    description="Type of dialog",
                    default="info",
                    options=["info", "warning", "error", "question", "custom"]
                ),
                ComponentParameter(
                    name="buttons",
                    type="list",
                    description="List of button labels",
                    default=["OK", "Cancel"]
                ),
                ComponentParameter(
                    name="modal",
                    type="bool",
                    description="Whether dialog is modal (blocks parent window)",
                    default=True
                ),
                ComponentParameter(
                    name="resizable",
                    type="bool",
                    description="Whether dialog can be resized",
                    default=False
                ),
                ComponentParameter(
                    name="icon",
                    type="str",
                    description="Icon to display in dialog",
                    default=None,
                    options=["info", "warning", "error", "question", None]
                ),
                ComponentParameter(
                    name="background_color",
                    type="str",
                    description="Background color of the dialog",
                    default="#f0f0f0"
                ),
                ComponentParameter(
                    name="text_color",
                    type="str",
                    description="Text color",
                    default="#000000"
                )
            ],
            examples=[
                "Info dialog: Dialog(title='Information', message='Operation completed successfully')",
                "Confirmation dialog: Dialog(title='Confirm', message='Are you sure?', dialog_type='question')",
                "Error dialog: Dialog(title='Error', message='An error occurred', dialog_type='error', buttons=['OK'])",
                "Custom dialog: Dialog(title='Custom', message='Custom content', buttons=['Yes', 'No', 'Cancel'])"
            ],
            dependencies=[],
            tags=["dialog", "modal", "popup", "window", "message", "confirmation"]
        )
        super().__init__(metadata)
        self._setup_templates()
    
    def _setup_templates(self):
        """Setup code templates for different frameworks."""
        
        # Tkinter template
        tkinter_template = '''import tkinter as tk
from tkinter import messagebox, ttk

class DialogWindow:
    def __init__(self, parent=None):
        self.result = None
        self.dialog = None
        
    def show_dialog(self):
        """Show the dialog and return result."""
        {dialog_code}
        return self.result
    
    def {button_handlers}
    
    def on_button_click(self, button_text):
        """Handle button click."""
        self.result = button_text
        print(f"Dialog button clicked: {button_text}")
        if self.dialog:
            self.dialog.destroy()

# Create and show dialog
dialog = DialogWindow(parent)
result = dialog.show_dialog()
print(f"Dialog result: {result}")
'''
        
        # PyQt6 template
        pyqt6_template = '''from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QMessageBox, QApplication
)
from PyQt6.QtCore import Qt, pyqtSlot
from PyQt6.QtGui import QFont, QIcon

class DialogWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.result = None
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the dialog UI."""
        self.setWindowTitle("{title}")
        self.setFixedSize({width}, {height})
        self.setModal({modal})
        {resizable_code}
        
        # Set background color
        self.setStyleSheet(f"background-color: {background_color};")
        
        # Main layout
        layout = QVBoxLayout()
        
        # Message label
        message_label = QLabel("{message}")
        message_label.setWordWrap(True)
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        message_label.setStyleSheet(f"color: {text_color}; font-size: 12pt;")
        layout.addWidget(message_label)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        buttons = {buttons}
        
        for button_text in buttons:
            button = QPushButton(button_text)
            button.clicked.connect(lambda checked, text=button_text: self.on_button_click(text))
            button_layout.addWidget(button)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    @pyqtSlot(str)
    def on_button_click(self, button_text):
        """Handle button click."""
        self.result = button_text
        print(f"Dialog button clicked: {button_text}")
        self.accept()
    
    @classmethod
    def show_dialog(cls, parent=None):
        """Show dialog and return result."""
        dialog = cls(parent)
        dialog.exec()
        return dialog.result

# Show dialog
result = DialogWindow.show_dialog(parent)
print(f"Dialog result: {result}")
'''
        
        # Kivy template
        kivy_template = '''from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle

class DialogWindow(Popup):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "{title}"
        self.size_hint = (None, None)
        self.size = ({width}, {height})
        self.auto_dismiss = False
        self.result = None
        
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Message label
        message_label = Label(
            text="{message}",
            text_size=(self.width - 40, None),
            halign='center',
            valign='middle',
            color=self._hex_to_rgba("{text_color}")
        )
        layout.add_widget(message_label)
        
        # Buttons layout
        button_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            spacing=10
        )
        
        buttons = {buttons}
        for button_text in buttons:
            button = Button(
                text=button_text,
                size_hint_x=1.0/len(buttons)
            )
            button.bind(on_press=lambda x, text=button_text: self.on_button_click(text))
            button_layout.add_widget(button)
        
        layout.add_widget(button_layout)
        self.content = layout
        
        # Set background color
        with self.canvas.before:
            Color(*self._hex_to_rgba("{background_color}"))
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)
    
    def on_button_click(self, button_text):
        """Handle button click."""
        self.result = button_text
        print(f"Dialog button clicked: {button_text}")
        self.dismiss()
    
    def _update_rect(self, instance, value):
        """Update background rectangle."""
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def _hex_to_rgba(self, hex_color):
        """Convert hex color to RGBA tuple."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4)) + (1.0,)
    
    @classmethod
    def show_dialog(cls, **kwargs):
        """Show dialog and return result."""
        dialog = cls(**kwargs)
        dialog.open()
        return dialog

# Show dialog
dialog = DialogWindow.show_dialog()
# Note: In Kivy, you would typically bind to dialog.bind(on_dismiss=callback)
# to handle the result when the dialog is closed
'''
        
        self.set_template(GUIFramework.TKINTER, tkinter_template)
        self.set_template(GUIFramework.PYQT6, pyqt6_template)
        self.set_template(GUIFramework.KIVY, kivy_template)
    
    def validate_parameters(self, **kwargs) -> Dict[str, Any]:
        """Validate dialog parameters."""
        validated = {}
        
        # Title parameter (required)
        title = kwargs.get('title', 'Dialog')
        if not isinstance(title, str):
            raise ValueError("Title must be a string")
        validated['title'] = title
        
        # Message parameter
        message = kwargs.get('message', 'This is a dialog message.')
        if not isinstance(message, str):
            raise ValueError("Message must be a string")
        validated['message'] = message
        
        # Width parameter
        width = kwargs.get('width', 400)
        if not isinstance(width, int) or width <= 0:
            raise ValueError("Width must be a positive integer")
        validated['width'] = width
        
        # Height parameter
        height = kwargs.get('height', 200)
        if not isinstance(height, int) or height <= 0:
            raise ValueError("Height must be a positive integer")
        validated['height'] = height
        
        # Dialog type parameter
        dialog_type = kwargs.get('dialog_type', 'info')
        valid_types = ["info", "warning", "error", "question", "custom"]
        if dialog_type not in valid_types:
            raise ValueError(f"Dialog type must be one of: {valid_types}")
        validated['dialog_type'] = dialog_type
        
        # Buttons parameter
        buttons = kwargs.get('buttons', ["OK", "Cancel"])
        if not isinstance(buttons, list) or not buttons:
            raise ValueError("Buttons must be a non-empty list")
        for button in buttons:
            if not isinstance(button, str):
                raise ValueError("All button labels must be strings")
        validated['buttons'] = buttons
        
        # Modal parameter
        modal = kwargs.get('modal', True)
        if not isinstance(modal, bool):
            raise ValueError("Modal must be a boolean")
        validated['modal'] = modal
        
        # Resizable parameter
        resizable = kwargs.get('resizable', False)
        if not isinstance(resizable, bool):
            raise ValueError("Resizable must be a boolean")
        validated['resizable'] = resizable
        
        # Icon parameter
        icon = kwargs.get('icon')
        valid_icons = ["info", "warning", "error", "question", None]
        if icon not in valid_icons:
            raise ValueError(f"Icon must be one of: {valid_icons}")
        validated['icon'] = icon
        
        # Color parameters
        background_color = kwargs.get('background_color', '#f0f0f0')
        if not isinstance(background_color, str) or not background_color.startswith('#'):
            raise ValueError("Background color must be a hex color string")
        validated['background_color'] = background_color
        
        text_color = kwargs.get('text_color', '#000000')
        if not isinstance(text_color, str) or not text_color.startswith('#'):
            raise ValueError("Text color must be a hex color string")
        validated['text_color'] = text_color
        
        return validated
    
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        """Generate dialog code for the specified framework."""
        validated_params = self.validate_parameters(**kwargs)
        template = self.get_template(framework)
        
        if not template:
            raise ValueError(f"Framework {framework.value} not supported")
        
        # Framework-specific parameters
        if framework == GUIFramework.TKINTER:
            dialog_type = validated_params['dialog_type']
            
            if dialog_type in ['info', 'warning', 'error', 'question'] and len(validated_params['buttons']) <= 2:
                # Use built-in messagebox
                if dialog_type == 'info':
                    dialog_code = f'self.result = messagebox.showinfo("{validated_params["title"]}", "{validated_params["message"]}")'
                elif dialog_type == 'warning':
                    dialog_code = f'self.result = messagebox.showwarning("{validated_params["title"]}", "{validated_params["message"]}")'
                elif dialog_type == 'error':
                    dialog_code = f'self.result = messagebox.showerror("{validated_params["title"]}", "{validated_params["message"]}")'
                elif dialog_type == 'question':
                    dialog_code = f'self.result = messagebox.askyesno("{validated_params["title"]}", "{validated_params["message"]}")'
            else:
                # Create custom dialog
                dialog_code = f'''self.dialog = tk.Toplevel(parent)
        self.dialog.title("{validated_params['title']}")
        self.dialog.geometry("{validated_params['width']}x{validated_params['height']}")
        self.dialog.configure(bg="{validated_params['background_color']}")
        {'self.dialog.transient(parent)' if validated_params['modal'] else ''}
        {'self.dialog.resizable(False, False)' if not validated_params['resizable'] else ''}
        
        # Message label
        label = tk.Label(self.dialog, text="{validated_params['message']}", 
                        bg="{validated_params['background_color']}", fg="{validated_params['text_color']}")
        label.pack(pady=20)
        
        # Buttons frame
        button_frame = tk.Frame(self.dialog, bg="{validated_params['background_color']}")
        button_frame.pack(pady=10)
        
        buttons = {validated_params['buttons']}
        for button_text in buttons:
            btn = tk.Button(button_frame, text=button_text, 
                           command=lambda t=button_text: self.on_button_click(t))
            btn.pack(side=tk.LEFT, padx=5)
        
        {'self.dialog.grab_set()' if validated_params['modal'] else ''}
        self.dialog.wait_window()'''
            
            # Generate button handlers
            button_handlers = "\n    ".join([f"def on_{btn.lower().replace(' ', '_')}_click(self):\n        self.on_button_click('{btn}')" 
                                           for btn in validated_params['buttons']])
            
            validated_params.update({
                'dialog_code': dialog_code,
                'button_handlers': button_handlers
            })
        
        elif framework == GUIFramework.PYQT6:
            resizable_code = "" if validated_params['resizable'] else "self.setFixedSize(self.size())"
            validated_params['resizable_code'] = resizable_code
        
        return template.format(**validated_params)