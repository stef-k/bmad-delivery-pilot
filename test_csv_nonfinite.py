import unittest

from core.csv_export import CsvExportError, to_csv


class CsvNonfiniteTests(unittest.TestCase):
    def test_rejects_nonfinite_floats(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value):
                with self.assertRaises(CsvExportError):
                    to_csv(["a"], [[value]])
