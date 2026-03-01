"""Programmer Calculator - Support for hex, binary, octal, and decimal operations."""


def parse_number(value):
    """Parse a number from various formats: hex (0x), binary (0b), octal (0o), or decimal.
    
    Args:
        value: String or integer to parse
        
    Returns:
        Integer value
        
    Raises:
        ValueError: If the value cannot be parsed
    """
    if isinstance(value, int):
        return value
    
    if isinstance(value, str):
        value = value.strip()
        try:
            # int() with base 0 automatically detects 0x, 0b, 0o prefixes
            return int(value, 0)
        except ValueError:
            raise ValueError(f"Invalid number format: {value}")
    
    raise ValueError(f"Unsupported type: {type(value)}")


def add(a, b):
    """Add two numbers."""
    return parse_number(a) + parse_number(b)


def sub(a, b):
    """Subtract b from a."""
    return parse_number(a) - parse_number(b)


def bitwise_and(a, b):
    """Bitwise AND operation."""
    return parse_number(a) & parse_number(b)


def bitwise_or(a, b):
    """Bitwise OR operation."""
    return parse_number(a) | parse_number(b)


def bitwise_xor(a, b):
    """Bitwise XOR operation."""
    return parse_number(a) ^ parse_number(b)


def bitwise_not(a):
    """Bitwise NOT operation.
    
    Note: Python's bitwise NOT (~) returns -(n+1) for n.
    For unsigned behavior, mask with appropriate bit width.
    """
    return ~parse_number(a)


def shift_left(a, count):
    """Left shift operation."""
    return parse_number(a) << parse_number(count)


def shift_right(a, count):
    """Right shift operation (arithmetic)."""
    return parse_number(a) >> parse_number(count)


def format_result(value, base='dec'):
    """Format result in specified base.
    
    Args:
        value: Integer value to format
        base: Output format - 'hex', 'bin', 'oct', or 'dec'
        
    Returns:
        Formatted string
    """
    if base == 'hex':
        return hex(value)
    elif base == 'bin':
        return bin(value)
    elif base == 'oct':
        return oct(value)
    else:
        return str(value)
