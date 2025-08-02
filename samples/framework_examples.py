#!/usr/bin/env python3
"""Framework-specific examples using Shadpy MCP.

This example demonstrates how to generate code for different
GUI frameworks (Tkinter, PyQt6, Kivy) using the same components.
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
from shadpy_mcp.components.base import GUIFramework


async def tkinter_example():
    """Generate Tkinter application example."""
    print("TKINTER EXAMPLE")
    print("=" * 50)
    
    framework = GUIFramework.TKINTER
    
    # Register components
    button_component = ButtonComponent()
    textbox_component = TextBoxComponent()
    list_component = ListComponent()
    
    registry.register(button_component)
    registry.register(textbox_component)
    registry.register(list_component)
    
    print("\n# Complete Tkinter Application")
    print("# " + "=" * 40)
    
    # Application header
    print("""
import tkinter as tk
from tkinter import ttk, messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo List - Tkinter")
        self.root.geometry("500x400")
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title label
        title_label = ttk.Label(main_frame, text="My Todo List", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
""")
    
    # Input textbox
    print("\n        # Task input textbox")
    input_params = {
        "placeholder": "Enter new task...",
        "width": 300,
        "height": 30,
        "font_size": 12
    }
    input_code = textbox_component.generate_code(framework, **input_params)
    print(f"        {input_code.replace(chr(10), chr(10) + '        ')}")
    
    # Add button
    print("\n        # Add task button")
    add_params = {
        "text": "Add Task",
        "width": 100,
        "height": 30,
        "command": "self.add_task",
        "bg_color": "#4CAF50",
        "fg_color": "white"
    }
    add_code = button_component.generate_code(framework, **add_params)
    print(f"        {add_code.replace(chr(10), chr(10) + '        ')}")
    
    # Task list
    print("\n        # Task list")
    list_params = {
        "items": ["Sample task 1", "Sample task 2", "Sample task 3"],
        "width": 400,
        "height": 200,
        "multi_select": True,
        "show_scrollbar": True,
        "font_size": 11
    }
    list_code = list_component.generate_code(framework, **list_params)
    print(f"        {list_code.replace(chr(10), chr(10) + '        ')}")
    
    # Delete button
    print("\n        # Delete selected button")
    delete_params = {
        "text": "Delete Selected",
        "width": 120,
        "height": 30,
        "command": "self.delete_selected",
        "bg_color": "#f44336",
        "fg_color": "white"
    }
    delete_code = button_component.generate_code(framework, **delete_params)
    print(f"        {delete_code.replace(chr(10), chr(10) + '        ')}")
    
    # Application footer
    print("""
    def add_task(self):
        task = self.task_entry.get()
        if task.strip():
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task!")
    
    def delete_selected(self):
        selected = self.task_listbox.curselection()
        if selected:
            for index in reversed(selected):
                self.task_listbox.delete(index)
        else:
            messagebox.showinfo("Info", "Please select tasks to delete!")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
""")


async def pyqt6_example():
    """Generate PyQt6 application example."""
    print("\n\nPYQT6 EXAMPLE")
    print("=" * 50)
    
    framework = GUIFramework.PYQT6
    
    print("\n# Complete PyQt6 Application")
    print("# " + "=" * 40)
    
    # Application header
    print("""
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class CalculatorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator - PyQt6")
        self.setGeometry(300, 300, 350, 400)
        
        self.result = 0
        self.current_input = ""
        self.operation = None
        
        self.setup_ui()
        
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        
        # Title
        title = QLabel("Simple Calculator")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(title)
""")
    
    # Display textbox
    print("\n        # Calculator display")
    display_params = {
        "placeholder": "0",
        "width": 300,
        "height": 50,
        "readonly": True,
        "font_size": 18
    }
    display_code = registry.get("textbox").generate_code(framework, **display_params)
    print(f"        {display_code.replace(chr(10), chr(10) + '        ')}")
    
    # Number buttons
    print("\n        # Number buttons layout")
    print("        buttons_layout = QVBoxLayout()")
    
    for row in range(3):
        print(f"\n        # Row {row + 1} buttons")
        print("        row_layout = QHBoxLayout()")
        
        for col in range(3):
            number = row * 3 + col + 1
            button_params = {
                "text": str(number),
                "width": 80,
                "height": 60,
                "command": f"lambda: self.number_clicked({number})",
                "bg_color": "#e0e0e0",
                "fg_color": "black"
            }
            button_code = registry.get("button").generate_code(framework, **button_params)
            print(f"        {button_code.replace(chr(10), chr(10) + '        ')}")
            print("        row_layout.addWidget(button)")
        
        print("        buttons_layout.addLayout(row_layout)")
    
    # Operation buttons
    print("\n        # Operation buttons")
    print("        ops_layout = QHBoxLayout()")
    
    operations = [('+', 'add'), ('-', 'subtract'), ('*', 'multiply'), ('/', 'divide')]
    for op_symbol, op_name in operations:
        op_params = {
            "text": op_symbol,
            "width": 60,
            "height": 60,
            "command": f"lambda: self.operation_clicked('{op_symbol}')",
            "bg_color": "#ff9800",
            "fg_color": "white"
        }
        op_code = registry.get("button").generate_code(framework, **op_params)
        print(f"        {op_code.replace(chr(10), chr(10) + '        ')}")
        print("        ops_layout.addWidget(button)")
    
    # Equals button
    print("\n        # Equals button")
    equals_params = {
        "text": "=",
        "width": 280,
        "height": 60,
        "command": "self.calculate",
        "bg_color": "#4CAF50",
        "fg_color": "white"
    }
    equals_code = registry.get("button").generate_code(framework, **equals_params)
    print(f"        {equals_code.replace(chr(10), chr(10) + '        ')}")
    
    # Application footer
    print("""
        layout.addLayout(buttons_layout)
        layout.addLayout(ops_layout)
        layout.addWidget(equals_button)
    
    def number_clicked(self, number):
        self.current_input += str(number)
        self.display.setText(self.current_input)
    
    def operation_clicked(self, op):
        if self.current_input:
            self.result = float(self.current_input)
            self.operation = op
            self.current_input = ""
            self.display.setText(f"{self.result} {op}")
    
    def calculate(self):
        if self.operation and self.current_input:
            try:
                current = float(self.current_input)
                if self.operation == '+':
                    result = self.result + current
                elif self.operation == '-':
                    result = self.result - current
                elif self.operation == '*':
                    result = self.result * current
                elif self.operation == '/':
                    if current != 0:
                        result = self.result / current
                    else:
                        QMessageBox.warning(self, "Error", "Division by zero!")
                        return
                
                self.display.setText(str(result))
                self.result = result
                self.current_input = ""
                self.operation = None
            except ValueError:
                QMessageBox.warning(self, "Error", "Invalid input!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    calculator = CalculatorApp()
    calculator.show()
    sys.exit(app.exec())
""")


async def kivy_example():
    """Generate Kivy application example."""
    print("\n\nKIVY EXAMPLE")
    print("=" * 50)
    
    framework = GUIFramework.KIVY
    
    print("\n# Complete Kivy Application")
    print("# " + "=" * 40)
    
    # Application header
    print("""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.metrics import dp

class MusicPlayerApp(App):
    def __init__(self):
        super().__init__()
        self.current_song = None
        self.playlist = ["Song 1", "Song 2", "Song 3", "Song 4", "Song 5"]
        
    def build(self):
        # Main layout
        main_layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        # Title
        title = Label(
            text="Music Player",
            size_hint_y=None,
            height=dp(50),
            font_size=dp(20),
            bold=True
        )
        main_layout.add_widget(title)
""")
    
    # Search textbox
    print("\n        # Search input")
    search_params = {
        "placeholder": "Search songs...",
        "width": 350,
        "height": 40,
        "font_size": 14
    }
    search_code = registry.get("textbox").generate_code(framework, **search_params)
    print(f"        {search_code.replace(chr(10), chr(10) + '        ')}")
    print("        main_layout.add_widget(search_input)")
    
    # Playlist
    print("\n        # Playlist")
    playlist_params = {
        "items": ["Song 1 - Artist A", "Song 2 - Artist B", "Song 3 - Artist C"],
        "width": 400,
        "height": 250,
        "multi_select": False,
        "show_scrollbar": True,
        "font_size": 12
    }
    playlist_code = registry.get("list").generate_code(framework, **playlist_params)
    print(f"        {playlist_code.replace(chr(10), chr(10) + '        ')}")
    print("        main_layout.add_widget(playlist)")
    
    # Control buttons layout
    print("\n        # Control buttons")
    print("        controls_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), spacing=dp(10))")
    
    # Play button
    play_params = {
        "text": "▶ Play",
        "width": 100,
        "height": 50,
        "command": "self.play_song",
        "bg_color": "#4CAF50",
        "fg_color": "white"
    }
    play_code = registry.get("button").generate_code(framework, **play_params)
    print(f"        {play_code.replace(chr(10), chr(10) + '        ')}")
    print("        controls_layout.add_widget(play_button)")
    
    # Pause button
    pause_params = {
        "text": "⏸ Pause",
        "width": 100,
        "height": 50,
        "command": "self.pause_song",
        "bg_color": "#ff9800",
        "fg_color": "white"
    }
    pause_code = registry.get("button").generate_code(framework, **pause_params)
    print(f"        {pause_code.replace(chr(10), chr(10) + '        ')}")
    print("        controls_layout.add_widget(pause_button)")
    
    # Stop button
    stop_params = {
        "text": "⏹ Stop",
        "width": 100,
        "height": 50,
        "command": "self.stop_song",
        "bg_color": "#f44336",
        "fg_color": "white"
    }
    stop_code = registry.get("button").generate_code(framework, **stop_params)
    print(f"        {stop_code.replace(chr(10), chr(10) + '        ')}")
    print("        controls_layout.add_widget(stop_button)")
    
    # Application footer
    print("""
        main_layout.add_widget(controls_layout)
        
        return main_layout
    
    def play_song(self, instance):
        if self.playlist:
            self.current_song = self.playlist[0]
            self.show_popup("Now Playing", f"Playing: {self.current_song}")
    
    def pause_song(self, instance):
        if self.current_song:
            self.show_popup("Paused", f"Paused: {self.current_song}")
    
    def stop_song(self, instance):
        if self.current_song:
            self.show_popup("Stopped", "Music stopped")
            self.current_song = None
    
    def show_popup(self, title, message):
        popup = Popup(
            title=title,
            content=Label(text=message),
            size_hint=(0.8, 0.4)
        )
        popup.open()

if __name__ == "__main__":
    MusicPlayerApp().run()
""")


async def framework_comparison():
    """Compare the same component across different frameworks."""
    print("\n\nFRAMEWORK COMPARISON")
    print("=" * 50)
    
    print("\nGenerating the same button component for all frameworks:")
    print("-" * 60)
    
    button_params = {
        "text": "Click Me!",
        "width": 150,
        "height": 40,
        "command": "on_button_click",
        "bg_color": "#2196F3",
        "fg_color": "white"
    }
    
    button_component = registry.get("button")
    
    for framework in [GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY]:
        print(f"\n{framework.value.upper()} Button:")
        print("-" * 20)
        
        try:
            code = button_component.generate_code(framework, **button_params)
            print(code)
        except Exception as e:
            print(f"Error: {e}")
    
    print("\n\nGenerating the same textbox component for all frameworks:")
    print("-" * 60)
    
    textbox_params = {
        "placeholder": "Enter text here...",
        "width": 200,
        "height": 30,
        "font_size": 12,
        "max_length": 100
    }
    
    textbox_component = registry.get("textbox")
    
    for framework in [GUIFramework.TKINTER, GUIFramework.PYQT6, GUIFramework.KIVY]:
        print(f"\n{framework.value.upper()} TextBox:")
        print("-" * 20)
        
        try:
            code = textbox_component.generate_code(framework, **textbox_params)
            print(code)
        except Exception as e:
            print(f"Error: {e}")


async def main():
    """Main example function."""
    print("Shadpy MCP - Framework-Specific Examples")
    print("=" * 60)
    
    # Register components
    components = [
        ButtonComponent(),
        TextBoxComponent(),
        ListComponent()
    ]
    
    for component in components:
        registry.register(component)
    
    # Run framework examples
    await tkinter_example()
    await pyqt6_example()
    await kivy_example()
    await framework_comparison()
    
    print("\n\nAll framework examples completed!")
    print("You can copy and run these complete applications.")


if __name__ == "__main__":
    asyncio.run(main())