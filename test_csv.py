import unittest

from core.csv_export import to_csv


class CsvTests(unittest.TestCase):
    def test_ordered(self):
        self.assertEqual(to_csv(["tag", "qty"], [["Desk", 20]]).read(), b"tag,qty\r\nDesk,20\r\n")
