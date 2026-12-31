import csv
import unittest
from io import TextIOWrapper

from core.csv_export import to_csv


class QuotedCsvTests(unittest.TestCase):
    def test_quoted_multiline_cell_round_trip(self):
        headers = ["id", "message"]
        rows = [["1", 'Café, "hello"\r\nworld'], ["2", "Next record"]]

        with TextIOWrapper(to_csv(headers, rows), encoding="utf-8", newline="") as stream:
            self.assertEqual(list(csv.reader(stream)), [headers, *rows])
