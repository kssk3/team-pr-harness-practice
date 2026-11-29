"""Exercise the rendered list with a repeated search result."""

import unittest
from xml.etree import ElementTree

from example.search_view import render_search_response


class DuplicateReplayTest(unittest.TestCase):
    def test_repeated_matches_keep_both_occurrences_in_order(self):
        page = ElementTree.fromstring(render_search_response(200, ["pen", "pen", "paper"]))
        self.assertEqual(
            [node.text for node in page.findall(".//li")], ["pen", "pen", "paper"]
        )
