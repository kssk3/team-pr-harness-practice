import unittest

from example.search import search_state


class SearchContractTest(unittest.TestCase):
    def test_ac_1_success_with_no_matches_shows_empty_state(self):
        self.assertEqual(search_state(200, []), "empty")

    def test_ac_2_server_failure_shows_error_state(self):
        self.assertEqual(search_state(500, []), "error")

    def test_ac_3_success_with_matches_shows_results(self):
        self.assertEqual(search_state(200, ["paper"]), "results")
