import unittest

from core.csv_export import to_csv


class CsvNullTests(unittest.TestCase):
    def test_none_is_an_empty_middle_field(self):
        stream = to_csv(["a", "b", "c"], [["left", None, "right"]])
        self.assertEqual(stream.read(), b"a,b,c\r\nleft,,right\r\n")
