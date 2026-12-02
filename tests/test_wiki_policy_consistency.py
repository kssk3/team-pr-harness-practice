"""Compare the declared wiki policy with the rendered search results."""

import unittest
from pathlib import Path
from xml.etree import ElementTree

from example.search_view import render_search_response


POLICY_PAGE = Path(__file__).resolve().parents[1] / "docs" / "search-policy-consistency.md"
POLICY_FIELD = "Preserve duplicates"


class WikiPolicyConsistencyTest(unittest.TestCase):
    def test_rendered_items_match_declared_duplicate_policy(self):
        field_lines = [
            line
            for line in POLICY_PAGE.read_text(encoding="utf-8").splitlines()
            if line.partition(":")[0].strip() == POLICY_FIELD
        ]
        self.assertEqual(
            len(field_lines), 1, f"{POLICY_PAGE.name} must declare exactly one {POLICY_FIELD} line"
        )
        self.assertIn(
            field_lines[0],
            (f"{POLICY_FIELD}: true", f"{POLICY_FIELD}: false"),
            f"{POLICY_PAGE.name} must use '{POLICY_FIELD}: true' or '{POLICY_FIELD}: false'",
        )

        items = ["pen", "pen", "paper"]
        preserve_duplicates = field_lines[0] == f"{POLICY_FIELD}: true"
        expected = items.copy() if preserve_duplicates else list(dict.fromkeys(items))
        page = ElementTree.fromstring(render_search_response(200, items))
        observed = [node.text for node in page.findall(".//li")]
        self.assertEqual(
            expected,
            observed,
            f"{POLICY_PAGE.name} declares '{field_lines[0]}'. "
            f"Policy expects {expected!r}; rendered HTML contains {observed!r}.",
        )
