"""String manipulation utilities."""


def reverse(s):
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word.

    Handles multiple spaces between words correctly.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split(" "))


def truncate(s, max_length, suffix="..."):
    """Truncate a string to max_length, adding suffix if truncated.

    Raises:
        TypeError: If s is not a string.
        ValueError: If max_length is less than length of suffix.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def pad_string(s, width, fill_char=" ", align="left"):
    """Pad a string to a given width.

    Args:
        s: The string to pad.
        width: The target width.
        fill_char: Character to use for padding.
        align: One of 'left', 'right', 'center'.

    Raises:
        TypeError: If s is not a string.
        ValueError: If align is not valid or fill_char is not a single character.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if len(fill_char) != 1:
        raise ValueError("fill_char must be a single character")
    if align not in ("left", "right", "center"):
        raise ValueError("align must be 'left', 'right', or 'center'")
    if len(s) >= width:
        return s
    if align == "left":
        return s + fill_char * (width - len(s))
    elif align == "right":
        return fill_char * (width - len(s)) + s
    else:
        left_pad = (width - len(s)) // 2
        right_pad = width - len(s) - left_pad
        return fill_char * left_pad + s + fill_char * right_pad
