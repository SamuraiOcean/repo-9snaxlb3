"""String validation utilities."""

import re


def is_email(s):
    """Check if a string is a valid email address (basic validation).

    Uses a simplified regex pattern for email validation.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, s))


def is_palindrome(s, ignore_case=True, ignore_spaces=True):
    """Check if a string is a palindrome.

    Args:
        s: The string to check.
        ignore_case: Whether to ignore case differences.
        ignore_spaces: Whether to ignore spaces.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = s
    if ignore_case:
        cleaned = cleaned.lower()
    if ignore_spaces:
        cleaned = cleaned.replace(" ", "")
    return cleaned == cleaned[::-1]


def is_numeric(s):
    """Check if a string represents a numeric value (int or float)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    try:
        float(s)
        return True
    except ValueError:
        return False


def contains_only(s, allowed_chars):
    """Check if a string contains only characters from allowed_chars.

    Args:
        s: The string to check.
        allowed_chars: A string of allowed characters.

    Raises:
        TypeError: If inputs are not strings.
    """
    if not isinstance(s, str) or not isinstance(allowed_chars, str):
        raise TypeError("Inputs must be strings")
    return all(c in allowed_chars for c in s)
