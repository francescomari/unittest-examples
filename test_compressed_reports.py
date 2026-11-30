import gzip
import io
import unittest

from compressed_reports import read_compressed_report, write_compressed_report


class CompressedReportTests(unittest.TestCase):
    def test_writes_valid_gzip_without_closing_the_stream(self):
        with io.BytesIO() as buffer:
            write_compressed_report(buffer, b"report data")

            self.assertFalse(buffer.closed)
            self.assertEqual(gzip.decompress(buffer.getvalue()), b"report data")

    def test_round_trip(self):
        for content in (b"", b"hello", b"\x00\xff\n"):
            with self.subTest(content=content), io.BytesIO() as buffer:
                write_compressed_report(buffer, content)
                buffer.seek(0)  # Writing leaves the cursor at the end.

                self.assertEqual(read_compressed_report(buffer), content)
                self.assertFalse(buffer.closed)

    def test_rejects_non_gzip_input(self):
        with (
            io.BytesIO(b"not a gzip file") as buffer,
            self.assertRaises(gzip.BadGzipFile),
        ):
            read_compressed_report(buffer)


if __name__ == "__main__":
    unittest.main()
