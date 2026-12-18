import unittest

from jp_spacing.spacing import add_spaces, format_markdown


class AddSpacesTest(unittest.TestCase):
    def test_adds_spaces_at_japanese_latin_boundaries(self) -> None:
        self.assertEqual("日本語 PostgreSQL18 データベース", add_spaces("日本語PostgreSQL18データベース"))

    def test_does_not_split_latin_tokens(self) -> None:
        self.assertEqual("RDBMS MVCC", add_spaces("RDBMS MVCC"))

    def test_does_not_add_spaces_next_to_punctuation(self) -> None:
        self.assertEqual("「PostgreSQL」、（SQL）。", add_spaces("「PostgreSQL」、（SQL）。"))

    def test_preserves_existing_whitespace_and_plain_numbers(self) -> None:
        self.assertEqual("日本語\tSQL と 18件", add_spaces("日本語\tSQLと 18件"))


class FormatMarkdownTest(unittest.TestCase):
    def test_preserves_code_and_link_destinations(self) -> None:
        source = (
            "日本語PostgreSQLの説明 `[日本語Code]`\n"
            "[日本語Link](https://example.com/日本語Path)\n"
            "\n"
            "```mermaid\n"
            "label[日本語Node]\n"
            "```\n"
        )
        expected = (
            "日本語 PostgreSQL の説明 `[日本語Code]`\n"
            "[日本語 Link](https://example.com/日本語Path)\n"
            "\n"
            "```mermaid\n"
            "label[日本語Node]\n"
            "```\n"
        )
        self.assertEqual(expected, format_markdown(source))


if __name__ == "__main__":
    unittest.main()
