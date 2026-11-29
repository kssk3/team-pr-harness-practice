import unittest

from example.search import search_state


class SearchSmokeTest(unittest.TestCase):
    def test_successful_search_with_matches_shows_results(self):
        self.assertEqual(search_state(200, ["paper"]), "results")
