"""Tests for the aggregate market ranking reproduction."""
import tempfile
import unittest
from pathlib import Path

from review_summary import Market, load_markets, rank_by_growth, rank_by_rate


class MarketAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.markets = load_markets(Path(__file__).with_name("summary_2024.csv"))

    def test_all_nine_markets_are_loaded(self):
        self.assertEqual(len(self.markets), 9)

    def test_highest_adoption(self):
        leader = rank_by_rate(self.markets)[0]
        self.assertEqual(leader.country, "Netherlands")
        self.assertAlmostEqual(leader.purchase_rate_pct_2024, 31.81)

    def test_highest_growth(self):
        leader = rank_by_growth(self.markets)[0]
        self.assertEqual(leader.country, "Germany")
        self.assertAlmostEqual(leader.change_pp_2022_2024, 4.63)

    def test_ties_have_deterministic_order(self):
        markets = [Market("B", 20, 1), Market("A", 20, 1)]
        for rank in (rank_by_rate, rank_by_growth):
            self.assertEqual([m.country for m in rank(markets)], ["A", "B"])

    def test_invalid_rate_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "invalid.csv"
            source.write_text(
                "country,purchase_rate_pct_2024,change_pp_2022_2024\n"
                "Example,101,2\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                load_markets(source)

    def test_missing_data_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "empty.csv"
            source.write_text(
                "country,purchase_rate_pct_2024,change_pp_2022_2024\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                load_markets(source)


if __name__ == "__main__":
    unittest.main()
