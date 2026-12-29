import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.lexicon import load_nrc_lexicon


class LexiconTests(unittest.TestCase):
    def read(self, data):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "lexicon.tsv"
            path.write_text(data, encoding="utf-8")
            return load_nrc_lexicon(path)

    def test_associations(self):
        data = ("\ufeffsun\tjoy\t1\n\n  \nSunset\tjoy\t0\n"
                "sun\tjoy\t1\nsun\ttrust\t1\n")
        self.assertEqual(self.read(data), {"joy": {"sun"}, "trust": {"sun"}})

    def test_invalid_rows_report_source_line(self):
        for row in ("bad", "sun\tjoy\t2", "\tjoy\t1", "sun\t\t0"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "line 3"):
                self.read("sun\tjoy\t1\n\n" + row)
