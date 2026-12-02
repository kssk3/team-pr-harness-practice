import re
import unittest
from html import unescape
from pathlib import Path


POLICY_PATH = Path(__file__).resolve().parents[1] / "docs" / "search-policy.md"
SOURCE_PR = "https://github.com/kssk3/team-pr-harness-practice/pull/3"


class WikiEvidenceTests(unittest.TestCase):
    def test_search_policy_links_to_its_source_pr(self):
        # The pilot format places the Source PR entry directly under the title.
        policy = POLICY_PATH.read_text(encoding="utf-8")
        source = re.match(
            rf"^# [^\n]+\n\nSource PR: \[([^\[\]<>\\`*_~\n]+)\]"
            rf"\({re.escape(SOURCE_PR)}\)(?:\n|$)",
            policy,
        )
        label = source.group(1) if source else ""
        label = re.sub(r"&[a-zA-Z0-9#]+;", lambda entity: unescape(entity.group()), label)
        # Braille pattern blank is printable in Python and has no dots.
        has_visible_label = any(
            char.isprintable() and not char.isspace() and char != "\u2800"
            for char in label
        )
        self.assertTrue(
            has_visible_label,
            f"docs/search-policy.md must give Source PR a visible Markdown link to {SOURCE_PR}.",
        )
