import pathlib
import tempfile
import unittest

import main


class EntryTest(unittest.TestCase):
    def test_entry_within_gate(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 140)
        self.assertTrue(main.ENTRY.strip())
        main.ENTRY.encode("utf-8")

    def test_entry_has_name_and_ritual(self):
        name, sep, ritual = main.ENTRY.partition(":")
        self.assertTrue(sep)
        self.assertIn("Day", name)
        self.assertGreater(len(ritual.strip()), 20)

    def test_write_creates_output_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = pathlib.Path(tmp) / "nested" / "entry.txt"
            main.write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), main.ENTRY)


if __name__ == "__main__":
    unittest.main()
