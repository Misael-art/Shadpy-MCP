"""Code generation utilities."""

from typing import Dict, Any, Optional
from jinja2 import Template, Environment, BaseLoader
import re


class CodeGenerator:
    """Utility class for generating GUI component code."""
    
    def __init__(self):
        self.env = Environment(loader=BaseLoader())
        self.env.filters['sanitize'] = self._sanitize_value
        self.env.filters['quote'] = self._quote_string
        self.env.filters['format_list'] = self._format_list
    
    def generate_from_template(self, template_str: str, **kwargs) -> str:
        """Generate code from a Jinja2 template string.
        
        Args:
            template_str: Jinja2 template string
            **kwargs: Template variables
            
        Returns:
            Generated code string
        """
        template = self.env.from_string(template_str)
        return template.render(**kwargs)
    
    def _sanitize_value(self, value: Any) -> str:
        """Sanitize a value for code generation.
        
        Args:
            value: Value to sanitize
            
        Returns:
            Sanitized string representation
        """
        if value is None:
            return "None"
        elif isinstance(value, bool):
            return "True" if value else "False"
        elif isinstance(value, str):
            # Escape quotes and special characters
            escaped = value.replace('\\', '\\\\')
            escaped = escaped.replace('"', '\\"')
            escaped = escaped.replace("'", "\\'")
            return f'"{escaped}"'
        elif isinstance(value, (int, float)):
            return str(value)
        elif isinstance(value, (list, tuple)):
            items = [self._sanitize_value(item) for item in value]
            return f"[{', '.join(items)}]"
        elif isinstance(value, dict):
            items = [f'{self._sanitize_value(k)}: {self._sanitize_value(v)}' 
                    for k, v in value.items()]
            return f"{{{', '.join(items)}}}"
        else:
            return str(value)
    
    def _quote_string(self, value: str) -> str:
        """Quote a string value.
        
        Args:
            value: String to quote
            
        Returns:
            Quoted string
        """
        if not isinstance(value, str):
            value = str(value)
        return f'"{value}"'
    
    def _format_list(self, items: list, separator: str = ", ") -> str:
        """Format a list of items.
        
        Args:
            items: List of items
            separator: Separator between items
            
        Returns:
            Formatted string
        """
        return separator.join(str(item) for item in items)
    
    @staticmethod
    def format_code(code: str, indent_size: int = 4) -> str:
        """Format generated code with proper indentation.
        
        Args:
            code: Code to format
            indent_size: Number of spaces per indent level
            
        Returns:
            Formatted code
        """
        lines = code.split('\n')
        formatted_lines = []
        indent_level = 0
        
        for line in lines:
            stripped = line.strip()
            
            # Skip empty lines
            if not stripped:
                formatted_lines.append('')
                continue
            
            # Decrease indent for closing brackets/keywords
            if any(stripped.startswith(keyword) for keyword in 
                   ['except:', 'elif ', 'else:', 'finally:', '}', ']', ')']):
                indent_level = max(0, indent_level - 1)
            
            # Add indented line
            indent = ' ' * (indent_level * indent_size)
            formatted_lines.append(f'{indent}{stripped}')
            
            # Increase indent for opening brackets/keywords
            if any(stripped.endswith(keyword) for keyword in 
                   [':', '{', '[', '(']) or any(keyword in stripped for keyword in 
                   ['if ', 'for ', 'while ', 'def ', 'class ', 'try:', 'with ']):
                if not any(stripped.endswith(keyword) for keyword in 
                          ['}', ']', ')']) and ':' in stripped:
                    indent_level += 1
        
        return '\n'.join(formatted_lines)
    
    @staticmethod
    def add_imports(code: str, imports: list) -> str:
        """Add import statements to the beginning of code.
        
        Args:
            code: Existing code
            imports: List of import statements
            
        Returns:
            Code with imports added
        """
        if not imports:
            return code
        
        import_lines = []
        for imp in imports:
            if not imp.strip().startswith(('import ', 'from ')):
                imp = f'import {imp}'
            import_lines.append(imp)
        
        # Add imports at the beginning
        imports_str = '\n'.join(import_lines)
        
        if code.strip():
            return f"{imports_str}\n\n{code}"
        else:
            return imports_str
    
    @staticmethod
    def wrap_in_function(code: str, function_name: str = "create_component", 
                        parameters: Optional[Dict[str, Any]] = None) -> str:
        """Wrap code in a function definition.
        
        Args:
            code: Code to wrap
            function_name: Name of the function
            parameters: Function parameters
            
        Returns:
            Code wrapped in function
        """
        if parameters is None:
            parameters = {}
        
        # Build parameter list
        param_list = []
        for name, default in parameters.items():
            if default is not None:
                if isinstance(default, str):
                    param_list.append(f'{name}="{default}"')
                else:
                    param_list.append(f'{name}={default}')
            else:
                param_list.append(name)
        
        params_str = ', '.join(param_list)
        
        # Indent the code
        indented_code = '\n'.join(f'    {line}' if line.strip() else line 
                                 for line in code.split('\n'))
        
        return f"def {function_name}({params_str}):\n{indented_code}"
    
    @staticmethod
    def add_docstring(code: str, docstring: str) -> str:
        """Add a docstring to code.
        
        Args:
            code: Code to add docstring to
            docstring: Docstring content
            
        Returns:
            Code with docstring added
        """
        if not docstring.strip():
            return code
        
        # Format docstring
        formatted_docstring = f'    """\n    {docstring}\n    """'
        
        # Find the first line after function definition
        lines = code.split('\n')
        if lines and lines[0].strip().startswith('def '):
            # Insert docstring after function definition
            return '\n'.join([lines[0], formatted_docstring] + lines[1:])
        else:
            # Add docstring at the beginning
            return f'"""\n{docstring}\n"""\n\n{code}'