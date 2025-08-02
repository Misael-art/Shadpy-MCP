"""Form component for Shadpy MCP."""

from typing import Dict, Any, List as ListType
from .base import BaseComponent, ComponentMetadata, ComponentParameter, GUIFramework


class FormComponent(BaseComponent):
    """Form component for creating input forms supporting multiple GUI frameworks."""
    
    def __init__(self):
        metadata = ComponentMetadata(
            name="Form",
            description="A form container with multiple input fields and validation",
            category="container",
            frameworks=[GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY],
            parameters=[
                ComponentParameter(
                    name="title",
                    type="str",
                    description="Form title",
                    default="Form"
                ),
                ComponentParameter(
                    name="fields",
                    type="list",
                    description="List of form fields with their properties",
                    default=[
                        {"name": "name", "label": "Name", "type": "text", "required": True},
                        {"name": "email", "label": "Email", "type": "email", "required": True},
                        {"name": "age", "label": "Age", "type": "number", "required": False}
                    ],
                    required=True
                ),
                ComponentParameter(
                    name="width",
                    type="int",
                    description="Form width in pixels",
                    default=400
                ),
                ComponentParameter(
                    name="height",
                    type="int",
                    description="Form height in pixels",
                    default=300
                ),
                ComponentParameter(
                    name="submit_button_text",
                    type="str",
                    description="Text for submit button",
                    default="Submit"
                ),
                ComponentParameter(
                    name="cancel_button_text",
                    type="str",
                    description="Text for cancel button",
                    default="Cancel"
                ),
                ComponentParameter(
                    name="show_cancel_button",
                    type="bool",
                    description="Whether to show cancel button",
                    default=True
                ),
                ComponentParameter(
                    name="validate_on_submit",
                    type="bool",
                    description="Whether to validate fields on submit",
                    default=True
                ),
                ComponentParameter(
                    name="background_color",
                    type="str",
                    description="Background color of the form",
                    default="#f8f9fa"
                ),
                ComponentParameter(
                    name="label_color",
                    type="str",
                    description="Color of field labels",
                    default="#333333"
                ),
                ComponentParameter(
                    name="border_color",
                    type="str",
                    description="Border color for input fields",
                    default="#ced4da"
                )
            ],
            examples=[
                "Simple form: Form(title='User Registration', fields=[{'name': 'username', 'label': 'Username', 'type': 'text', 'required': True}])",
                "Contact form: Form(title='Contact Us', fields=[{'name': 'name', 'label': 'Name', 'type': 'text'}, {'name': 'message', 'label': 'Message', 'type': 'textarea'}])",
                "Login form: Form(title='Login', fields=[{'name': 'username', 'label': 'Username', 'type': 'text'}, {'name': 'password', 'label': 'Password', 'type': 'password'}])"
            ],
            dependencies=[],
            tags=["form", "input", "fields", "validation", "submit", "container"]
        )
        super().__init__(metadata)
        self._setup_templates()
    
    def _setup_templates(self):
        """Setup code templates for different frameworks."""
        
        # Tkinter template
        tkinter_template = '''import tkinter as tk
from tkinter import ttk, messagebox
import re

class FormWidget:
    def __init__(self, parent=None):
        self.parent = parent
        self.fields = {}
        self.field_widgets = {}
        self.form_data = {}
        self.setup_form()
    
    def setup_form(self):
        """Setup the form UI."""
        # Main frame
        self.form_frame = tk.Frame(
            self.parent,
            bg="{background_color}",
            width={width},
            height={height}
        )
        self.form_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(
            self.form_frame,
            text="{title}",
            font=("Arial", 16, "bold"),
            bg="{background_color}",
            fg="{label_color}"
        )
        title_label.pack(pady=(0, 20))
        
        # Fields
        fields_data = {fields}
        for field in fields_data:
            self.create_field(field)
        
        # Buttons frame
        button_frame = tk.Frame(self.form_frame, bg="{background_color}")
        button_frame.pack(pady=20)
        
        # Submit button
        submit_btn = tk.Button(
            button_frame,
            text="{submit_button_text}",
            command=self.on_submit,
            bg="#007bff",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20
        )
        submit_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Cancel button
        {cancel_button_code}
    
    def create_field(self, field_data):
        """Create a form field."""
        field_frame = tk.Frame(self.form_frame, bg="{background_color}")
        field_frame.pack(fill=tk.X, pady=5)
        
        # Label
        label_text = field_data['label']
        if field_data.get('required', False):
            label_text += " *"
        
        label = tk.Label(
            field_frame,
            text=label_text,
            bg="{background_color}",
            fg="{label_color}",
            font=("Arial", 10)
        )
        label.pack(anchor=tk.W)
        
        # Input widget
        field_type = field_data.get('type', 'text')
        if field_type == 'textarea':
            widget = tk.Text(
                field_frame,
                height=4,
                font=("Arial", 10),
                relief="solid",
                bd=1
            )
        else:
            show_char = '*' if field_type == 'password' else ''
            widget = tk.Entry(
                field_frame,
                font=("Arial", 10),
                relief="solid",
                bd=1,
                show=show_char
            )
        
        widget.pack(fill=tk.X, pady=(2, 0))
        
        # Store field info
        self.fields[field_data['name']] = field_data
        self.field_widgets[field_data['name']] = widget
    
    def validate_field(self, field_name, value):
        """Validate a field value."""
        field = self.fields[field_name]
        
        # Required validation
        if field.get('required', False) and not value.strip():
            return False, f"{field['label']} is required"
        
        # Type validation
        field_type = field.get('type', 'text')
        if field_type == 'email' and value:
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, value):
                return False, f"{field['label']} must be a valid email"
        elif field_type == 'number' and value:
            try:
                float(value)
            except ValueError:
                return False, f"{field['label']} must be a number"
        
        return True, ""
    
    def on_submit(self):
        """Handle form submission."""
        self.form_data = {}
        errors = []
        
        # Collect and validate data
        for field_name, widget in self.field_widgets.items():
            if isinstance(widget, tk.Text):
                value = widget.get("1.0", tk.END).strip()
            else:
                value = widget.get().strip()
            
            self.form_data[field_name] = value
            
            if {validate_on_submit}:
                is_valid, error_msg = self.validate_field(field_name, value)
                if not is_valid:
                    errors.append(error_msg)
        
        # Show validation errors
        if errors:
            messagebox.showerror("Validation Error", "\n".join(errors))
            return
        
        # Process form data
        print(f"Form submitted: {self.form_data}")
        messagebox.showinfo("Success", "Form submitted successfully!")
    
    def on_cancel(self):
        """Handle form cancellation."""
        print("Form cancelled")
        # Clear form or close window
        for widget in self.field_widgets.values():
            if isinstance(widget, tk.Text):
                widget.delete("1.0", tk.END)
            else:
                widget.delete(0, tk.END)

# Create form
form = FormWidget(parent)
'''
        
        # PyQt6 template
        pyqt6_template = '''from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QTextEdit, QPushButton, QMessageBox, QFormLayout
)
from PyQt6.QtCore import Qt, pyqtSlot
from PyQt6.QtGui import QFont
import re

class FormWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.fields = {}
        self.field_widgets = {}
        self.form_data = {}
        self.setup_form()
    
    def setup_form(self):
        """Setup the form UI."""
        self.setFixedSize({width}, {height})
        self.setStyleSheet(f"background-color: {background_color};")
        
        # Main layout
        main_layout = QVBoxLayout()
        
        # Title
        title_label = QLabel("{title}")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title_label.setStyleSheet(f"color: {label_color}; margin-bottom: 20px;")
        main_layout.addWidget(title_label)
        
        # Form layout
        form_layout = QFormLayout()
        
        # Fields
        fields_data = {fields}
        for field in fields_data:
            self.create_field(field, form_layout)
        
        main_layout.addLayout(form_layout)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        # Submit button
        submit_btn = QPushButton("{submit_button_text}")
        submit_btn.setStyleSheet(
            "QPushButton { background-color: #007bff; color: white; "
            "font-weight: bold; padding: 8px 20px; border: none; }"
            "QPushButton:hover { background-color: #0056b3; }"
        )
        submit_btn.clicked.connect(self.on_submit)
        button_layout.addWidget(submit_btn)
        
        # Cancel button
        {cancel_button_code}
        
        main_layout.addLayout(button_layout)
        self.setLayout(main_layout)
    
    def create_field(self, field_data, form_layout):
        """Create a form field."""
        # Label
        label_text = field_data['label']
        if field_data.get('required', False):
            label_text += " *"
        
        label = QLabel(label_text)
        label.setStyleSheet(f"color: {label_color}; font-weight: bold;")
        
        # Input widget
        field_type = field_data.get('type', 'text')
        if field_type == 'textarea':
            widget = QTextEdit()
            widget.setMaximumHeight(80)
        else:
            widget = QLineEdit()
            if field_type == 'password':
                widget.setEchoMode(QLineEdit.EchoMode.Password)
        
        widget.setStyleSheet(
            f"border: 1px solid {border_color}; padding: 5px; "
            "background-color: white;"
        )
        
        # Store field info
        self.fields[field_data['name']] = field_data
        self.field_widgets[field_data['name']] = widget
        
        form_layout.addRow(label, widget)
    
    def validate_field(self, field_name, value):
        """Validate a field value."""
        field = self.fields[field_name]
        
        # Required validation
        if field.get('required', False) and not value.strip():
            return False, f"{field['label']} is required"
        
        # Type validation
        field_type = field.get('type', 'text')
        if field_type == 'email' and value:
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, value):
                return False, f"{field['label']} must be a valid email"
        elif field_type == 'number' and value:
            try:
                float(value)
            except ValueError:
                return False, f"{field['label']} must be a number"
        
        return True, ""
    
    @pyqtSlot()
    def on_submit(self):
        """Handle form submission."""
        self.form_data = {}
        errors = []
        
        # Collect and validate data
        for field_name, widget in self.field_widgets.items():
            if isinstance(widget, QTextEdit):
                value = widget.toPlainText().strip()
            else:
                value = widget.text().strip()
            
            self.form_data[field_name] = value
            
            if {validate_on_submit}:
                is_valid, error_msg = self.validate_field(field_name, value)
                if not is_valid:
                    errors.append(error_msg)
        
        # Show validation errors
        if errors:
            QMessageBox.critical(self, "Validation Error", "\n".join(errors))
            return
        
        # Process form data
        print(f"Form submitted: {self.form_data}")
        QMessageBox.information(self, "Success", "Form submitted successfully!")
    
    @pyqtSlot()
    def on_cancel(self):
        """Handle form cancellation."""
        print("Form cancelled")
        # Clear form
        for widget in self.field_widgets.values():
            if isinstance(widget, QTextEdit):
                widget.clear()
            else:
                widget.clear()

# Create form
form = FormWidget(parent)
form.show()
'''
        
        # Kivy template
        kivy_template = '''from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.graphics import Color, Rectangle
import re

class FormWidget(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint = (None, None)
        self.size = ({width}, {height})
        self.padding = 20
        self.spacing = 10
        
        self.fields = {}
        self.field_widgets = {}
        self.form_data = {}
        
        # Set background color
        with self.canvas.before:
            Color(*self._hex_to_rgba("{background_color}"))
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)
        
        self.setup_form()
    
    def setup_form(self):
        """Setup the form UI."""
        # Title
        title_label = Label(
            text="{title}",
            size_hint_y=None,
            height=40,
            font_size=18,
            bold=True,
            color=self._hex_to_rgba("{label_color}")
        )
        self.add_widget(title_label)
        
        # Fields container
        fields_layout = GridLayout(
            cols=1,
            size_hint_y=None,
            spacing=10
        )
        fields_layout.bind(minimum_height=fields_layout.setter('height'))
        
        # Fields
        fields_data = {fields}
        for field in fields_data:
            self.create_field(field, fields_layout)
        
        self.add_widget(fields_layout)
        
        # Buttons layout
        button_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            spacing=10
        )
        
        # Submit button
        submit_btn = Button(
            text="{submit_button_text}",
            size_hint_x=0.5,
            background_color=self._hex_to_rgba("#007bff")
        )
        submit_btn.bind(on_press=self.on_submit)
        button_layout.add_widget(submit_btn)
        
        # Cancel button
        {cancel_button_code}
        
        self.add_widget(button_layout)
    
    def create_field(self, field_data, parent_layout):
        """Create a form field."""
        field_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=80,
            spacing=5
        )
        
        # Label
        label_text = field_data['label']
        if field_data.get('required', False):
            label_text += " *"
        
        label = Label(
            text=label_text,
            size_hint_y=None,
            height=30,
            text_size=(self.width - 40, None),
            halign='left',
            valign='middle',
            color=self._hex_to_rgba("{label_color}")
        )
        field_container.add_widget(label)
        
        # Input widget
        field_type = field_data.get('type', 'text')
        widget = TextInput(
            size_hint_y=None,
            height=40,
            multiline=(field_type == 'textarea'),
            password=(field_type == 'password'),
            background_color=self._hex_to_rgba("#ffffff")
        )
        
        field_container.add_widget(widget)
        
        # Store field info
        self.fields[field_data['name']] = field_data
        self.field_widgets[field_data['name']] = widget
        
        parent_layout.add_widget(field_container)
    
    def validate_field(self, field_name, value):
        """Validate a field value."""
        field = self.fields[field_name]
        
        # Required validation
        if field.get('required', False) and not value.strip():
            return False, f"{field['label']} is required"
        
        # Type validation
        field_type = field.get('type', 'text')
        if field_type == 'email' and value:
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, value):
                return False, f"{field['label']} must be a valid email"
        elif field_type == 'number' and value:
            try:
                float(value)
            except ValueError:
                return False, f"{field['label']} must be a number"
        
        return True, ""
    
    def on_submit(self, instance):
        """Handle form submission."""
        self.form_data = {}
        errors = []
        
        # Collect and validate data
        for field_name, widget in self.field_widgets.items():
            value = widget.text.strip()
            self.form_data[field_name] = value
            
            if {validate_on_submit}:
                is_valid, error_msg = self.validate_field(field_name, value)
                if not is_valid:
                    errors.append(error_msg)
        
        # Show validation errors or success
        if errors:
            self.show_popup("Validation Error", "\n".join(errors))
        else:
            print(f"Form submitted: {self.form_data}")
            self.show_popup("Success", "Form submitted successfully!")
    
    def on_cancel(self, instance):
        """Handle form cancellation."""
        print("Form cancelled")
        # Clear form
        for widget in self.field_widgets.values():
            widget.text = ""
    
    def show_popup(self, title, message):
        """Show a popup message."""
        popup = Popup(
            title=title,
            content=Label(text=message),
            size_hint=(0.8, 0.4)
        )
        popup.open()
    
    def _update_rect(self, instance, value):
        """Update background rectangle."""
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def _hex_to_rgba(self, hex_color):
        """Convert hex color to RGBA tuple."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4)) + (1.0,)

# Create form
form = FormWidget()
'''
        
        self.set_template(GUIFramework.TKINTER, tkinter_template)
        self.set_template(GUIFramework.PYQT6, pyqt6_template)
        self.set_template(GUIFramework.KIVY, kivy_template)
    
    def validate_parameters(self, **kwargs) -> Dict[str, Any]:
        """Validate form parameters."""
        validated = {}
        
        # Title parameter
        title = kwargs.get('title', 'Form')
        if not isinstance(title, str):
            raise ValueError("Title must be a string")
        validated['title'] = title
        
        # Fields parameter (required)
        fields = kwargs.get('fields', [
            {"name": "name", "label": "Name", "type": "text", "required": True},
            {"name": "email", "label": "Email", "type": "email", "required": True},
            {"name": "age", "label": "Age", "type": "number", "required": False}
        ])
        
        if not isinstance(fields, list) or not fields:
            raise ValueError("Fields must be a non-empty list")
        
        # Validate each field
        valid_field_types = ['text', 'email', 'password', 'number', 'textarea']
        for field in fields:
            if not isinstance(field, dict):
                raise ValueError("Each field must be a dictionary")
            
            if 'name' not in field or 'label' not in field:
                raise ValueError("Each field must have 'name' and 'label' properties")
            
            if not isinstance(field['name'], str) or not field['name']:
                raise ValueError("Field name must be a non-empty string")
            
            if not isinstance(field['label'], str) or not field['label']:
                raise ValueError("Field label must be a non-empty string")
            
            field_type = field.get('type', 'text')
            if field_type not in valid_field_types:
                raise ValueError(f"Field type must be one of: {valid_field_types}")
            
            required = field.get('required', False)
            if not isinstance(required, bool):
                raise ValueError("Field required property must be a boolean")
        
        validated['fields'] = fields
        
        # Width parameter
        width = kwargs.get('width', 400)
        if not isinstance(width, int) or width <= 0:
            raise ValueError("Width must be a positive integer")
        validated['width'] = width
        
        # Height parameter
        height = kwargs.get('height', 300)
        if not isinstance(height, int) or height <= 0:
            raise ValueError("Height must be a positive integer")
        validated['height'] = height
        
        # Button text parameters
        submit_button_text = kwargs.get('submit_button_text', 'Submit')
        if not isinstance(submit_button_text, str):
            raise ValueError("Submit button text must be a string")
        validated['submit_button_text'] = submit_button_text
        
        cancel_button_text = kwargs.get('cancel_button_text', 'Cancel')
        if not isinstance(cancel_button_text, str):
            raise ValueError("Cancel button text must be a string")
        validated['cancel_button_text'] = cancel_button_text
        
        # Show cancel button parameter
        show_cancel_button = kwargs.get('show_cancel_button', True)
        if not isinstance(show_cancel_button, bool):
            raise ValueError("Show cancel button must be a boolean")
        validated['show_cancel_button'] = show_cancel_button
        
        # Validate on submit parameter
        validate_on_submit = kwargs.get('validate_on_submit', True)
        if not isinstance(validate_on_submit, bool):
            raise ValueError("Validate on submit must be a boolean")
        validated['validate_on_submit'] = validate_on_submit
        
        # Color parameters
        color_params = {
            'background_color': '#f8f9fa',
            'label_color': '#333333',
            'border_color': '#ced4da'
        }
        
        for param, default in color_params.items():
            color = kwargs.get(param, default)
            if not isinstance(color, str) or not color.startswith('#'):
                raise ValueError(f"{param} must be a hex color string")
            validated[param] = color
        
        return validated
    
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        """Generate form code for the specified framework."""
        validated_params = self.validate_parameters(**kwargs)
        template = self.get_template(framework)
        
        if not template:
            raise ValueError(f"Framework {framework.value} not supported")
        
        # Framework-specific parameters
        if validated_params['show_cancel_button']:
            if framework == GUIFramework.TKINTER:
                cancel_button_code = f'''cancel_btn = tk.Button(
            button_frame,
            text="{validated_params['cancel_button_text']}",
            command=self.on_cancel,
            bg="#6c757d",
            fg="white",
            font=("Arial", 10),
            padx=20
        )
        cancel_btn.pack(side=tk.LEFT)'''
            elif framework == GUIFramework.PYQT6:
                cancel_button_code = f'''cancel_btn = QPushButton("{validated_params['cancel_button_text']}")
        cancel_btn.setStyleSheet(
            "QPushButton {{ background-color: #6c757d; color: white; "
            "padding: 8px 20px; border: none; }}"
            "QPushButton:hover {{ background-color: #545b62; }}"
        )
        cancel_btn.clicked.connect(self.on_cancel)
        button_layout.addWidget(cancel_btn)'''
            elif framework == GUIFramework.KIVY:
                cancel_button_code = f'''cancel_btn = Button(
            text="{validated_params['cancel_button_text']}",
            size_hint_x=0.5,
            background_color=self._hex_to_rgba("#6c757d")
        )
        cancel_btn.bind(on_press=self.on_cancel)
        button_layout.add_widget(cancel_btn)'''
        else:
            cancel_button_code = "# No cancel button"
        
        validated_params['cancel_button_code'] = cancel_button_code
        
        return template.format(**validated_params)