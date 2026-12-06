"""Run each acceptance layer separately using python3 -m unittest."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from editor import open_title, save_title, valid_title


class Validation(unittest.TestCase):
    def test_accepts_title_and_rejects_whitespace(self):
        self.assertTrue(valid_title("First record"))
        self.assertFalse(valid_title("  "))


class SaveAndReopen(unittest.TestCase):
    def test_rejected_save_preserves_previous_title(self):
        with TemporaryDirectory() as directory:
            record = Path(directory) / "record.txt"
            self.assertTrue(save_title(record, "First record"))
            self.assertFalse(save_title(record, "  "))
            self.assertEqual(open_title(record), "First record")
