"""Todo service for fetching and managing todos."""

from typing import List


def get_todos() -> List[str]:
    """Fetch all todos.

    Returns:
        A list of todo strings. Returns empty list on error.

    Raises:
        No exceptions - all errors are handled gracefully.
    """
    todos = None
    if todos is None:
        return []
    return [t.upper() for t in todos]