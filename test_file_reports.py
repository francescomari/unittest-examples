import tempfile
import unittest
from pathlib import Path

from file_reports import write_report


class ReportTests(unittest.TestCase):
    def setUp(self):
        # Each test gets its own directory, not a shared fixture.
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)

    def tearDown(self):
        self.temporary_directory.cleanup()

    def test_creates_missing_directories_and_writes_utf8(self):
        output = write_report(self.root / "nested", "report.txt", "caf\u00e9")

        self.assertEqual(output, self.root / "nested" / "report.txt")
        self.assertEqual(output.read_text(encoding="utf-8"), "caf\u00e9")

    def test_replaces_an_existing_report(self):
        write_report(self.root, "report.txt", "old content")

        output = write_report(self.root, "report.txt", "new")

        self.assertEqual(output.read_text(encoding="utf-8"), "new")


class CleanupReportTests(unittest.TestCase):
    def setUp(self):
        temporary_directory = tempfile.TemporaryDirectory()
        # Register immediately: cleanups run even if later setUp code fails.
        self.addCleanup(temporary_directory.cleanup)
        self.root = Path(temporary_directory.name)

    def test_writes_an_empty_report(self):
        output = write_report(self.root, "empty.txt", "")

        self.assertTrue(output.is_file())
        self.assertEqual(output.read_bytes(), b"")


if __name__ == "__main__":
    unittest.main()
