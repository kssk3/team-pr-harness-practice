"""Replay the three-result ordering case against the practice renderer."""

import unittest
from xml.etree import ElementTree

from example.search_view import render_search_response


class SearchReplayTest(unittest.TestCase):
    def test_three_matches_keep_input_order(self):
        page = ElementTree.fromstring(render_search_response(200, ["pen", "paper", "book"]))
        self.assertEqual([node.text for node in page.findall("./h1")], ["검색 결과"])
        self.assertEqual(
            [node.text for node in page.findall(".//li")], ["pen", "paper", "book"]
        )
