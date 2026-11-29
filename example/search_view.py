"""Render the search response for the practice UI."""

from html import escape

from example.search import search_state


def render_search_response(status: int, items: list[str]) -> str:
    """Render a search state and show matches only in the results view."""
    state = search_state(status, items)
    heading = {
        "empty": "검색 결과가 없어요",
        "error": "검색을 완료하지 못했어요",
        "results": "검색 결과",
    }[state]
    matches = ""
    if state == "results":
        matches = "<ul>" + "".join(f"<li>{escape(item)}</li>" for item in dict.fromkeys(items)) + "</ul>"
    return f"<main><h1>{heading}</h1>{matches}</main>"
