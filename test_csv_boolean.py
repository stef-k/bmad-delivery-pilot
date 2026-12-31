import unittest

from core.csv_export import to_csv


class CsvBooleanTests(unittest.TestCase):
    def test_lowercase_booleans(self):
        stream = to_csv(["a", "b"], [[True, False]])
        self.assertEqual(stream.read(), b"a,b\r\ntrue,false\r\n")
