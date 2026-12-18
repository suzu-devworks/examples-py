import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from jp_spacing.cli import main


class MainTest(unittest.TestCase):
    def test_reads_standard_input_when_no_path_is_given(self) -> None:
        stdout = io.StringIO()

        with (
            patch("sys.argv", ["jp-spacing"]),
            patch("sys.stdin", io.StringIO("日本語PostgreSQL\n")),
            patch("sys.stdout", stdout),
        ):
            exit_code = main()

        self.assertEqual(0, exit_code)
        self.assertEqual("日本語 PostgreSQL\n", stdout.getvalue())

    def test_formats_markdown_file_output(self) -> None:
        stdout = io.StringIO()

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "document.md"
            path.write_text("日本語PostgreSQL `[日本語Code]`\n", encoding="utf-8")

            with patch("sys.argv", ["jp-spacing", str(path)]), patch("sys.stdout", stdout):
                exit_code = main()

        self.assertEqual(0, exit_code)
        self.assertEqual("日本語 PostgreSQL `[日本語Code]`\n", stdout.getvalue())

    def test_write_updates_file_in_place(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "document.txt"
            path.write_text("日本語PostgreSQL\n", encoding="utf-8")

            with patch("sys.argv", ["jp-spacing", "--write", str(path)]):
                exit_code = main()

            self.assertEqual(0, exit_code)
            self.assertEqual(
                "日本語 PostgreSQL\n",
                path.read_text(encoding="utf-8"),
            )

    def test_check_reports_file_and_returns_failure_when_changed(self) -> None:
        stdout = io.StringIO()

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "document.txt"
            path.write_text("日本語PostgreSQL\n", encoding="utf-8")

            with patch("sys.argv", ["jp-spacing", "--check", str(path)]), patch("sys.stdout", stdout):
                exit_code = main()

        self.assertEqual(1, exit_code)
        self.assertEqual(f"{path}\n", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
