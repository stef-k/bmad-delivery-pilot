import csv
import unittest
from datetime import date, datetime
from io import StringIO

from core.csv_export import CsvExportError, to_csv


class CsvTests(unittest.TestCase):
    def test_ordered(self):
        self.assertEqual(to_csv(["tag", "qty"], [["Desk", 20]]).read(), b"tag,qty\r\nDesk,20\r\n")

    def test_invalid_collections(self):
        labels = ("tag", "qty")
        records = (("Desk", 20), ("Chair", 3))
        matrix = memoryview(b"abcd").cast("B", shape=(2, 2))
        for headers, rows, row in (
            (set(labels), set(records), set(records[1])),
            (frozenset(labels), frozenset(records), frozenset(records[1])),
            (dict.fromkeys(labels).keys(), dict.fromkeys(records).keys(),
             dict.fromkeys(records[1]).keys()),
            (memoryview(b"ab"), memoryview(b""), memoryview(b"cd")),
            (matrix, matrix, matrix),
        ):
            with self.subTest(headers=headers):
                self.assertRaises(CsvExportError, to_csv, headers, records)
            with self.subTest(rows=rows):
                self.assertRaises(CsvExportError, to_csv, labels, rows)
            with self.subTest(row=row):
                self.assertRaises(CsvExportError, to_csv, labels, [records[0], row])

    def read_table(self, headers, rows):
        text = to_csv(headers, rows).read().decode("utf-8")
        return list(csv.reader(StringIO(text, newline="")))

    def test_ordered_collections(self):
        def generate(values):
            yield from values

        for collection in (list, tuple, generate):
            with self.subTest(collection=collection):
                headers = collection(["tag", "qty"])
                rows = collection([collection(["Desk", 20]), collection(["Chair", 3])])
                self.assertEqual(self.read_table(headers, rows),
                                 [["tag", "qty"], ["Desk", "20"], ["Chair", "3"]])

    def test_supported_values(self):
        headers = ["name", "qty", "price", "new", "sold", "day", "time", "note"]
        row = ["Café, table", 20, 2.5, True, False, date(2026, 1, 2),
               datetime(2026, 1, 2, 9, 30), None]
        self.assertEqual(self.read_table(headers, [row]), [
            headers, ["Café, table", "20", "2.5", "true", "false", "2026-01-02",
                      "2026-01-02T09:30:00", ""],
        ])
