import unittest
from xml.etree import ElementTree

from example.search_view import render_search_response


class SearchViewTest(unittest.TestCase):
    def assert_view(self, status, items, expected_heading, expected_items):
        page = ElementTree.fromstring(render_search_response(status, items))
        self.assertEqual(page.tag, "main")
        self.assertEqual([node.text for node in page.findall("./h1")], [expected_heading])
        self.assertEqual([node.text for node in page.findall(".//li")], expected_items)

    def test_ac_1_empty_success_renders_empty_heading(self):
        self.assert_view(200, [], "검색 결과가 없어요", [])

    def test_ac_2_failed_search_renders_error_heading(self):
        self.assert_view(500, [], "검색을 완료하지 못했어요", [])

    def test_ac_3_success_renders_heading_and_matches(self):
        self.assert_view(200, ["paper", "pen"], "검색 결과", ["paper", "pen"])
