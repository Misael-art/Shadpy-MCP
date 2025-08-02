"""Parameter validation utilities."""

from typing import Any, Dict, List, Optional, Union
import re


class ValidationError(Exception):
    """Exception raised when parameter validation fails."""
    pass


class ParameterValidator:
    """Utility class for validating component parameters."""
    
    @staticmethod
    def validate_type(value: Any, expected_type: str, param_name: str) -> Any:
        """Validate parameter type.
        
        Args:
            value: Value to validate
            expected_type: Expected type string
            param_name: Parameter name for error messages
            
        Returns:
            Validated and potentially converted value
            
        Raises:
            ValidationError: If validation fails
        """
        if value is None:
            return None
        
        try:
            if expected_type == "str":
                return str(value)
            elif expected_type == "int":
                if isinstance(value, bool):
                    raise ValidationError(f"Parameter '{param_name}' cannot be boolean when int is expected")
                return int(value)
            elif expected_type == "float":
                if isinstance(value, bool):
                    raise ValidationError(f"Parameter '{param_name}' cannot be boolean when float is expected")
                return float(value)
            elif expected_type == "bool":
                if isinstance(value, str):
                    if value.lower() in ('true', '1', 'yes', 'on'):
                        return True
                    elif value.lower() in ('false', '0', 'no', 'off'):
                        return False
                    else:
                        raise ValidationError(f"Parameter '{param_name}' has invalid boolean value: {value}")
                return bool(value)
            elif expected_type == "list":
                if isinstance(value, str):
                    # Try to parse comma-separated string
                    return [item.strip() for item in value.split(',') if item.strip()]
                elif isinstance(value, (list, tuple)):
                    return list(value)
                else:
                    raise ValidationError(f"Parameter '{param_name}' must be a list or comma-separated string")
            elif expected_type == "dict":
                if isinstance(value, dict):
                    return value
                else:
                    raise ValidationError(f"Parameter '{param_name}' must be a dictionary")
            else:
                # Unknown type, return as-is
                return value
                
        except (ValueError, TypeError) as e:
            raise ValidationError(
                f"Parameter '{param_name}' cannot be converted to {expected_type}: {str(e)}"
            )
    
    @staticmethod
    def validate_range(value: Union[int, float], min_val: Optional[Union[int, float]] = None, 
                      max_val: Optional[Union[int, float]] = None, param_name: str = "") -> Union[int, float]:
        """Validate numeric range.
        
        Args:
            value: Numeric value to validate
            min_val: Minimum allowed value
            max_val: Maximum allowed value
            param_name: Parameter name for error messages
            
        Returns:
            Validated value
            
        Raises:
            ValidationError: If value is out of range
        """
        if min_val is not None and value < min_val:
            raise ValidationError(
                f"Parameter '{param_name}' value {value} is below minimum {min_val}"
            )
        
        if max_val is not None and value > max_val:
            raise ValidationError(
                f"Parameter '{param_name}' value {value} is above maximum {max_val}"
            )
        
        return value
    
    @staticmethod
    def validate_options(value: Any, options: List[Any], param_name: str = "") -> Any:
        """Validate value against allowed options.
        
        Args:
            value: Value to validate
            options: List of allowed options
            param_name: Parameter name for error messages
            
        Returns:
            Validated value
            
        Raises:
            ValidationError: If value is not in options
        """
        if value not in options:
            raise ValidationError(
                f"Parameter '{param_name}' value '{value}' is not in allowed options: {options}"
            )
        
        return value
    
    @staticmethod
    def validate_string_length(value: str, min_length: Optional[int] = None, 
                              max_length: Optional[int] = None, param_name: str = "") -> str:
        """Validate string length.
        
        Args:
            value: String to validate
            min_length: Minimum allowed length
            max_length: Maximum allowed length
            param_name: Parameter name for error messages
            
        Returns:
            Validated string
            
        Raises:
            ValidationError: If string length is invalid
        """
        if min_length is not None and len(value) < min_length:
            raise ValidationError(
                f"Parameter '{param_name}' length {len(value)} is below minimum {min_length}"
            )
        
        if max_length is not None and len(value) > max_length:
            raise ValidationError(
                f"Parameter '{param_name}' length {len(value)} is above maximum {max_length}"
            )
        
        return value
    
    @staticmethod
    def validate_pattern(value: str, pattern: str, param_name: str = "") -> str:
        """Validate string against regex pattern.
        
        Args:
            value: String to validate
            pattern: Regex pattern
            param_name: Parameter name for error messages
            
        Returns:
            Validated string
            
        Raises:
            ValidationError: If string doesn't match pattern
        """
        if not re.match(pattern, value):
            raise ValidationError(
                f"Parameter '{param_name}' value '{value}' does not match pattern '{pattern}'"
            )
        
        return value
    
    @staticmethod
    def validate_color(value: str, param_name: str = "") -> str:
        """Validate color value (hex, rgb, or named color).
        
        Args:
            value: Color value to validate
            param_name: Parameter name for error messages
            
        Returns:
            Validated color value
            
        Raises:
            ValidationError: If color format is invalid
        """
        if not value:
            return value
        
        # Check hex color format
        hex_pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
        if re.match(hex_pattern, value):
            return value
        
        # Check rgb/rgba format
        rgb_pattern = r'^rgba?\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*(,\s*[0-9.]+\s*)?\)$'
        if re.match(rgb_pattern, value):
            return value
        
        # Check named colors (basic set)
        named_colors = {
            'red', 'green', 'blue', 'yellow', 'orange', 'purple', 'pink',
            'brown', 'black', 'white', 'gray', 'grey', 'cyan', 'magenta',
            'lime', 'navy', 'maroon', 'olive', 'teal', 'silver', 'gold'
        }
        
        if value.lower() in named_colors:
            return value
        
        raise ValidationError(
            f"Parameter '{param_name}' has invalid color format: '{value}'. "
            f"Use hex (#RRGGBB), rgb(r,g,b), rgba(r,g,b,a), or named colors."
        )
    
    @staticmethod
    def validate_required_parameters(parameters: Dict[str, Any], 
                                   required_params: List[str]) -> None:
        """Validate that all required parameters are present.
        
        Args:
            parameters: Dictionary of parameters
            required_params: List of required parameter names
            
        Raises:
            ValidationError: If required parameters are missing
        """
        missing_params = []
        
        for param in required_params:
            if param not in parameters or parameters[param] is None:
                missing_params.append(param)
        
        if missing_params:
            raise ValidationError(
                f"Missing required parameters: {', '.join(missing_params)}"
            )
    
    @staticmethod
    def sanitize_identifier(value: str, param_name: str = "") -> str:
        """Sanitize a string to be a valid Python identifier.
        
        Args:
            value: String to sanitize
            param_name: Parameter name for error messages
            
        Returns:
            Sanitized identifier
            
        Raises:
            ValidationError: If string cannot be made into valid identifier
        """
        if not value:
            raise ValidationError(f"Parameter '{param_name}' cannot be empty")
        
        # Remove invalid characters and replace with underscore
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', value)
        
        # Ensure it starts with letter or underscore
        if sanitized[0].isdigit():
            sanitized = f'_{sanitized}'
        
        # Check if it's a valid identifier
        if not sanitized.isidentifier():
            raise ValidationError(
                f"Parameter '{param_name}' value '{value}' cannot be made into a valid identifier"
            )
        
        return sanitized