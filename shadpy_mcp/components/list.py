"""List component for Shadpy MCP."""

from typing import Dict, Any, List as ListType
from .base import BaseComponent, ComponentMetadata, ComponentParameter, GUIFramework


class ListComponent(BaseComponent):
    """List component for displaying selectable items supporting multiple GUI frameworks."""
    
    def __init__(self):
        metadata = ComponentMetadata(
            name="List",
            description="A list widget for displaying and selecting items",
            category="display",
            frameworks=[GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY],
            parameters=[
                ComponentParameter(
                    name="items",
                    type="list",
                    description="List of items to display",
                    default=["Item 1", "Item 2", "Item 3"],
                    required=True
                ),
                ComponentParameter(
                    name="width",
                    type="int",
                    description="List width in pixels",
                    default=200
                ),
                ComponentParameter(
                    name="height",
                    type="int",
                    description="List height in pixels",
                    default=150
                ),
                ComponentParameter(
                    name="multi_select",
                    type="bool",
                    description="Whether to allow multiple item selection",
                    default=False
                ),
                ComponentParameter(
                    name="show_scrollbar",
                    type="bool",
                    description="Whether to show scrollbar when needed",
                    default=True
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
                    description="Background color of the list",
                    default="#ffffff"
                ),
                ComponentParameter(
                    name="text_color",
                    type="str",
                    description="Text color",
                    default="#000000"
                ),
                ComponentParameter(
                    name="selection_color",
                    type="str",
                    description="Selection highlight color",
                    default="#0078d4"
                ),
                ComponentParameter(
                    name="border_color",
                    type="str",
                    description="Border color",
                    default="#cccccc"
                )
            ],
            examples=[
                "Simple list: List(items=['Apple', 'Banana', 'Orange'])",
                "Multi-select list: List(items=['Option 1', 'Option 2'], multi_select=True)",
                "Styled list: List(items=['Red', 'Green', 'Blue'], selection_color='#ff6b6b')"
            ],
            dependencies=[],
            tags=["list", "listbox", "selection", "items", "display", "widget"]
        )
        super().__init__(metadata)
        self._setup_templates()
    
    def _setup_templates(self):
        """Setup code templates for different frameworks."""
        
        # Tkinter template
        tkinter_template = '''import tkinter as tk
from tkinter import ttk

def on_selection_change(event=None):
    """Selection change handler."""
    selection = listbox.curselection()
    if selection:
        selected_items = [listbox.get(i) for i in selection]
        print(f"Selected items: {selected_items}")

# Create listbox with scrollbar
frame = tk.Frame(parent)
frame.pack(pady=5)

listbox = tk.Listbox(
    frame,
    width={char_width},
    height={char_height},
    selectmode={select_mode},
    font=("Arial", {font_size}),
    bg="{background_color}",
    fg="{text_color}",
    selectbackground="{selection_color}",
    relief="solid",
    bd=1
)

# Add scrollbar if needed
{scrollbar_code}

# Add items
items = {items}
for item in items:
    listbox.insert(tk.END, item)

# Bind selection event
listbox.bind("<<ListboxSelect>>", on_selection_change)

listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
'''
        
        # PyQt6 template
        pyqt6_template = '''from PyQt6.QtWidgets import QListWidget, QListWidgetItem, QAbstractItemView
from PyQt6.QtCore import pyqtSlot
from PyQt6.QtGui import QFont

class ListWidget:
    def __init__(self, parent=None):
        self.listbox = QListWidget(parent)
        self.listbox.setFixedSize({width}, {height})
        
        # Set selection mode
        {selection_mode}
        
        # Set font
        font = QFont("Arial", {font_size})
        self.listbox.setFont(font)
        
        # Set style
        self.listbox.setStyleSheet(
            f"QListWidget {{"
            f"    background-color: {background_color};"
            f"    color: {text_color};"
            f"    border: 1px solid {border_color};"
            f"}}"
            f"QListWidget::item:selected {{"
            f"    background-color: {selection_color};"
            f"    color: white;"
            f"}}"
        )
        
        # Add items
        items = {items}
        for item in items:
            list_item = QListWidgetItem(str(item))
            self.listbox.addItem(list_item)
        
        # Connect signals
        self.listbox.itemSelectionChanged.connect(self.on_selection_change)
    
    @pyqtSlot()
    def on_selection_change(self):
        """Selection change handler."""
        selected_items = [item.text() for item in self.listbox.selectedItems()]
        print(f"Selected items: {selected_items}")
'''
        
        # Kivy template
        kivy_template = '''from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.graphics import Color, Rectangle

class ListWidget(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint = (None, None)
        self.size = ({width}, {height})
        self.selected_items = []
        self.multi_select = {multi_select}
        
        # Create scrollable container
        scroll = ScrollView()
        self.items_layout = GridLayout(
            cols=1,
            size_hint_y=None,
            spacing=2
        )
        self.items_layout.bind(minimum_height=self.items_layout.setter('height'))
        
        # Add items
        items = {items}
        for item in items:
            self.add_item(str(item))
        
        scroll.add_widget(self.items_layout)
        self.add_widget(scroll)
    
    def add_item(self, text):
        """Add an item to the list."""
        item_button = Button(
            text=text,
            size_hint_y=None,
            height=30,
            font_size={font_size},
            background_color=self._hex_to_rgba("{background_color}"),
            color=self._hex_to_rgba("{text_color}")
        )
        item_button.bind(on_press=self.on_item_select)
        self.items_layout.add_widget(item_button)
    
    def on_item_select(self, instance):
        """Handle item selection."""
        if self.multi_select:
            if instance.text in self.selected_items:
                self.selected_items.remove(instance.text)
                instance.background_color = self._hex_to_rgba("{background_color}")
            else:
                self.selected_items.append(instance.text)
                instance.background_color = self._hex_to_rgba("{selection_color}")
        else:
            # Clear previous selection
            for child in self.items_layout.children:
                child.background_color = self._hex_to_rgba("{background_color}")
            
            # Set new selection
            self.selected_items = [instance.text]
            instance.background_color = self._hex_to_rgba("{selection_color}")
        
        print(f"Selected items: {self.selected_items}")
    
    def _hex_to_rgba(self, hex_color):
        """Convert hex color to RGBA tuple."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4)) + (1.0,)
'''
        
        self.set_template(GUIFramework.TKINTER, tkinter_template)
        self.set_template(GUIFramework.PYQT6, pyqt6_template)
        self.set_template(GUIFramework.KIVY, kivy_template)
    
    def validate_parameters(self, **kwargs) -> Dict[str, Any]:
        """Validate list parameters."""
        validated = {}
        
        # Items parameter (required)
        items = kwargs.get('items', ["Item 1", "Item 2", "Item 3"])
        if not isinstance(items, list):
            raise ValueError("Items must be a list")
        if not items:
            raise ValueError("Items list cannot be empty")
        validated['items'] = items
        
        # Width parameter
        width = kwargs.get('width', 200)
        if not isinstance(width, int) or width <= 0:
            raise ValueError("Width must be a positive integer")
        validated['width'] = width
        
        # Height parameter
        height = kwargs.get('height', 150)
        if not isinstance(height, int) or height <= 0:
            raise ValueError("Height must be a positive integer")
        validated['height'] = height
        
        # Multi-select parameter
        multi_select = kwargs.get('multi_select', False)
        if not isinstance(multi_select, bool):
            raise ValueError("Multi_select must be a boolean")
        validated['multi_select'] = multi_select
        
        # Show scrollbar parameter
        show_scrollbar = kwargs.get('show_scrollbar', True)
        if not isinstance(show_scrollbar, bool):
            raise ValueError("Show_scrollbar must be a boolean")
        validated['show_scrollbar'] = show_scrollbar
        
        # Font size parameter
        font_size = kwargs.get('font_size', 12)
        if not isinstance(font_size, int) or font_size <= 0:
            raise ValueError("Font size must be a positive integer")
        validated['font_size'] = font_size
        
        # Color parameters
        color_params = {
            'background_color': '#ffffff',
            'text_color': '#000000',
            'selection_color': '#0078d4',
            'border_color': '#cccccc'
        }
        
        for param, default in color_params.items():
            color = kwargs.get(param, default)
            if not isinstance(color, str) or not color.startswith('#'):
                raise ValueError(f"{param} must be a hex color string")
            validated[param] = color
        
        return validated
    
    def generate_code(self, framework: GUIFramework, **kwargs) -> str:
        """Generate list code for the specified framework."""
        validated_params = self.validate_parameters(**kwargs)
        template = self.get_template(framework)
        
        if not template:
            raise ValueError(f"Framework {framework.value} not supported")
        
        # Framework-specific parameters
        if framework == GUIFramework.TKINTER:
            # Calculate character-based dimensions for Tkinter
            char_width = max(10, validated_params['width'] // 10)
            char_height = max(5, validated_params['height'] // 20)
            
            select_mode = "tk.EXTENDED" if validated_params['multi_select'] else "tk.SINGLE"
            
            scrollbar_code = ""
            if validated_params['show_scrollbar']:
                scrollbar_code = '''scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)'''
            
            validated_params.update({
                'char_width': char_width,
                'char_height': char_height,
                'select_mode': select_mode,
                'scrollbar_code': scrollbar_code
            })
        
        elif framework == GUIFramework.PYQT6:
            if validated_params['multi_select']:
                selection_mode = "self.listbox.setSelectionMode(QAbstractItemView.SelectionMode.MultiSelection)"
            else:
                selection_mode = "self.listbox.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)"
            
            validated_params['selection_mode'] = selection_mode
        
        return template.format(**validated_params)