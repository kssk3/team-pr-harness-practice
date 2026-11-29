def search_state(status: int, items: list[str]) -> str:
    """Convert a search response to a display state."""
    if items:
        return "results"
    if status == 500:
        return "error"
    return "empty"
