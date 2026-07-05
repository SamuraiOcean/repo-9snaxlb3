"""String search utilities."""


def find_all(text, pattern):
    """Find all occurrences of pattern in text.

    Returns a list of starting indices where pattern is found.

    Raises:
        TypeError: If inputs are not strings.
        ValueError: If pattern is empty.
    """
    if not isinstance(text, str) or not isinstance(pattern, str):
        raise TypeError("Inputs must be strings")
    if not pattern:
        raise ValueError("Pattern cannot be empty")
    indices = []
    start = 0
    while True:
        idx = text.find(pattern, start)
        if idx == -1:
            break
        indices.append(idx)
        start = idx + 1
    return indices


def count_occurrences(text, pattern, case_sensitive=True):
    """Count non-overlapping occurrences of pattern in text.

    Args:
        text: The text to search in.
        pattern: The pattern to search for.
        case_sensitive: Whether to respect case.

    Raises:
        TypeError: If inputs are not strings.
        ValueError: If pattern is empty.
    """
    if not isinstance(text, str) or not isinstance(pattern, str):
        raise TypeError("Inputs must be strings")
    if not pattern:
        raise ValueError("Pattern cannot be empty")
    if not case_sensitive:
        text = text.lower()
        pattern = pattern.lower()
    return text.count(pattern)


def longest_common_prefix(strings):
    """Find the longest common prefix among a list of strings.

    Returns an empty string if the list is empty or no common prefix exists.

    Raises:
        TypeError: If any element is not a string.
    """
    if not strings:
        return ""
    for s in strings:
        if not isinstance(s, str):
            raise TypeError("All elements must be strings")
    prefix = strings[0]
    for s in strings[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def levenshtein_distance(s1, s2):
    """Calculate the Levenshtein (edit) distance between two strings.

    Raises:
        TypeError: If inputs are not strings.
    """
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Inputs must be strings")
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]
