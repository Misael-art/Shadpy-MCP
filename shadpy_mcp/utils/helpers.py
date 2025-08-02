"""Helper functions and utilities."""

from typing import Any, Dict, List, Optional, Union
import re
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def format_code(code: str, indent_size: int = 4) -> str:
    """Format code with proper indentation.
    
    Args:
        code: Code to format
        indent_size: Number of spaces per indent level
        
    Returns:
        Formatted code string
    """
    if not code.strip():
        return code
    
    lines = code.split('\n')
    formatted_lines = []
    indent_level = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Skip empty lines
        if not stripped:
            formatted_lines.append('')
            continue
        
        # Decrease indent for closing brackets and certain keywords
        if any(stripped.startswith(keyword) for keyword in 
               ['except:', 'elif ', 'else:', 'finally:', '}', ']', ')']):
            indent_level = max(0, indent_level - 1)
        
        # Special handling for 'elif' and 'else' - they should be at same level as 'if'
        current_indent = indent_level
        if stripped.startswith(('elif ', 'else:')):
            current_indent = max(0, indent_level)
        
        # Add indented line
        indent = ' ' * (current_indent * indent_size)
        formatted_lines.append(f'{indent}{stripped}')
        
        # Increase indent for opening brackets and certain keywords
        if (stripped.endswith(':') and 
            any(keyword in stripped for keyword in 
                ['if ', 'for ', 'while ', 'def ', 'class ', 'try:', 'with ', 'elif ', 'else:'])):
            indent_level += 1
        elif any(stripped.endswith(keyword) for keyword in ['{', '[', '(']):
            indent_level += 1
    
    return '\n'.join(formatted_lines)


def sanitize_parameter(value: Any, param_type: str = "str") -> Any:
    """Sanitize a parameter value for safe code generation.
    
    Args:
        value: Value to sanitize
        param_type: Expected parameter type
        
    Returns:
        Sanitized value
    """
    if value is None:
        return None
    
    if param_type == "str":
        # Escape special characters in strings
        if isinstance(value, str):
            # Escape backslashes first
            value = value.replace('\\', '\\\\')
            # Escape quotes
            value = value.replace('"', '\\"')
            value = value.replace("'", "\\'")
            # Escape newlines and tabs
            value = value.replace('\n', '\\n')
            value = value.replace('\t', '\\t')
            value = value.replace('\r', '\\r')
        return str(value)
    
    elif param_type == "int":
        try:
            return int(value)
        except (ValueError, TypeError):
            logger.warning(f"Could not convert {value} to int, using 0")
            return 0
    
    elif param_type == "float":
        try:
            return float(value)
        except (ValueError, TypeError):
            logger.warning(f"Could not convert {value} to float, using 0.0")
            return 0.0
    
    elif param_type == "bool":
        if isinstance(value, str):
            return value.lower() in ('true', '1', 'yes', 'on')
        return bool(value)
    
    elif param_type == "list":
        if isinstance(value, str):
            # Try to parse as JSON first
            try:
                parsed = json.loads(value)
                if isinstance(parsed, list):
                    return parsed
            except json.JSONDecodeError:
                pass
            # Fall back to comma-separated parsing
            return [item.strip() for item in value.split(',') if item.strip()]
        elif isinstance(value, (list, tuple)):
            return list(value)
        else:
            return [value]
    
    elif param_type == "dict":
        if isinstance(value, str):
            try:
                parsed = json.loads(value)
                if isinstance(parsed, dict):
                    return parsed
            except json.JSONDecodeError:
                pass
            return {"value": value}
        elif isinstance(value, dict):
            return value
        else:
            return {"value": value}
    
    return value


def validate_component_name(name: str) -> bool:
    """Validate component name format.
    
    Args:
        name: Component name to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not name or not isinstance(name, str):
        return False
    
    # Component names should be lowercase, alphanumeric with underscores
    pattern = r'^[a-z][a-z0-9_]*$'
    return bool(re.match(pattern, name))


def generate_component_uri(component_name: str) -> str:
    """Generate MCP resource URI for a component.
    
    Args:
        component_name: Name of the component
        
    Returns:
        MCP resource URI
    """
    return f"component://{component_name.lower()}"


def parse_component_uri(uri: str) -> Optional[str]:
    """Parse component name from MCP resource URI.
    
    Args:
        uri: MCP resource URI
        
    Returns:
        Component name if valid URI, None otherwise
    """
    if not uri or not isinstance(uri, str):
        return None
    
    if uri.startswith("component://"):
        return uri[12:]  # Remove "component://" prefix
    
    return None


def merge_parameters(defaults: Dict[str, Any], provided: Dict[str, Any]) -> Dict[str, Any]:
    """Merge default parameters with provided parameters.
    
    Args:
        defaults: Default parameter values
        provided: Provided parameter values
        
    Returns:
        Merged parameters dictionary
    """
    merged = defaults.copy()
    merged.update(provided)
    return merged


def filter_none_values(data: Dict[str, Any]) -> Dict[str, Any]:
    """Filter out None values from a dictionary.
    
    Args:
        data: Dictionary to filter
        
    Returns:
        Dictionary with None values removed
    """
    return {k: v for k, v in data.items() if v is not None}


def convert_to_snake_case(name: str) -> str:
    """Convert string to snake_case.
    
    Args:
        name: String to convert
        
    Returns:
        Snake case string
    """
    # Insert underscore before uppercase letters
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    # Insert underscore before uppercase letters that follow lowercase letters
    s2 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.lower()


def convert_to_camel_case(name: str) -> str:
    """Convert string to camelCase.
    
    Args:
        name: String to convert
        
    Returns:
        Camel case string
    """
    components = name.split('_')
    return components[0] + ''.join(word.capitalize() for word in components[1:])


def convert_to_pascal_case(name: str) -> str:
    """Convert string to PascalCase.
    
    Args:
        name: String to convert
        
    Returns:
        Pascal case string
    """
    components = name.split('_')
    return ''.join(word.capitalize() for word in components)


def safe_filename(filename: str) -> str:
    """Convert string to safe filename.
    
    Args:
        filename: Filename to sanitize
        
    Returns:
        Safe filename string
    """
    # Remove or replace unsafe characters
    safe = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Remove leading/trailing spaces and dots
    safe = safe.strip(' .')
    # Ensure it's not empty
    if not safe:
        safe = 'unnamed'
    return safe


def get_file_extension(framework: str) -> str:
    """Get appropriate file extension for framework.
    
    Args:
        framework: GUI framework name
        
    Returns:
        File extension
    """
    return ".py"  # All frameworks use Python files


def create_directory_if_not_exists(path: Union[str, Path]) -> Path:
    """Create directory if it doesn't exist.
    
    Args:
        path: Directory path
        
    Returns:
        Path object
    """
    path_obj = Path(path)
    path_obj.mkdir(parents=True, exist_ok=True)
    return path_obj


def read_file_safe(file_path: Union[str, Path], encoding: str = 'utf-8') -> Optional[str]:
    """Safely read file content.
    
    Args:
        file_path: Path to file
        encoding: File encoding
        
    Returns:
        File content or None if error
    """
    try:
        with open(file_path, 'r', encoding=encoding) as f:
            return f.read()
    except (IOError, OSError, UnicodeDecodeError) as e:
        logger.error(f"Error reading file {file_path}: {e}")
        return None


def write_file_safe(file_path: Union[str, Path], content: str, 
                   encoding: str = 'utf-8') -> bool:
    """Safely write content to file.
    
    Args:
        file_path: Path to file
        content: Content to write
        encoding: File encoding
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Create directory if it doesn't exist
        path_obj = Path(file_path)
        path_obj.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w', encoding=encoding) as f:
            f.write(content)
        return True
    except (IOError, OSError, UnicodeEncodeError) as e:
        logger.error(f"Error writing file {file_path}: {e}")
        return False


def truncate_string(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate string to maximum length.
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        suffix: Suffix to add if truncated
        
    Returns:
        Truncated string
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix


def format_error_message(error: Exception, context: str = "") -> str:
    """Format error message with context.
    
    Args:
        error: Exception object
        context: Additional context
        
    Returns:
        Formatted error message
    """
    error_type = type(error).__name__
    error_msg = str(error)
    
    if context:
        return f"{context}: {error_type}: {error_msg}"
    else:
        return f"{error_type}: {error_msg}"