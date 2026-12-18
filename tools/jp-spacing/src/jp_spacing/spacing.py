"""Add spaces between Japanese characters and adjacent Latin tokens."""

from __future__ import annotations

import re

JAPANESE_PATTERN = re.compile(
    r"[\u3005\u3006\u3041-\u3096\u30A1-\u30FA\u30FC-\u30FF"
    r"\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF]"
)
LATIN_TOKEN_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9_]*")
FENCE_PATTERN = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})")
INLINE_PROTECTED_PATTERN = re.compile(
    r"""
    (`+)(?:(?!\1).)*?\1
    |<[^>\n]+>
    |\]\([^) \n]+(?:\s+["'][^"']*["'])?\)
    """,
    re.VERBOSE,
)


def _is_japanese(character: str) -> bool:
    return bool(JAPANESE_PATTERN.fullmatch(character))


def add_spaces(text: str) -> str:
    """Add a space only at direct Japanese/Latin token boundaries."""
    output: list[str] = []
    index = 0

    while index < len(text):
        match = LATIN_TOKEN_PATTERN.match(text, index)
        if match:
            start, end = match.span()
            if (
                start > 0
                and _is_japanese(text[start - 1])
                and (not output or not output[-1].endswith((" ", "\t", "\n")))
            ):
                output.append(" ")
            output.append(match.group())
            if end < len(text) and _is_japanese(text[end]):
                output.append(" ")
            index = end
        else:
            output.append(text[index])
            index += 1

    return "".join(output)


def format_markdown(text: str) -> str:
    """Format Markdown prose without changing code or link destinations."""
    output: list[str] = []
    fence_character: str | None = None
    fence_length = 0

    for line in text.splitlines(keepends=True):
        fence = FENCE_PATTERN.match(line)
        if fence:
            marker = fence.group(1)
            if fence_character is None:
                fence_character = marker[0]
                fence_length = len(marker)
            elif marker[0] == fence_character and len(marker) >= fence_length:
                fence_character = None
                fence_length = 0
            output.append(line)
            continue

        if fence_character is not None:
            output.append(line)
            continue

        cursor = 0
        formatted_parts: list[str] = []
        for protected in INLINE_PROTECTED_PATTERN.finditer(line):
            formatted_parts.append(add_spaces(line[cursor : protected.start()]))
            formatted_parts.append(protected.group())
            cursor = protected.end()
        formatted_parts.append(add_spaces(line[cursor:]))
        output.append("".join(formatted_parts))

    return "".join(output)
