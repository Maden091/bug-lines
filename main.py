"""make.fun entry: bug-lines-01."""

import os
import re

LINE = "Your robot vacuum keeps bumping into walls ever since I put googly eyes over its sensors."

_URL_RE = re.compile(
    r"(https?|ftp)://|www\.|\b[a-z0-9-]+\.(com|org|net|io|dev|fun)\b",
    re.IGNORECASE,
)


def validate_line(line: str) -> None:
    """Validate that the entry line meets all length, word-count, and format rules."""
    if not isinstance(line, str) or not line or "\n" in line or "\r" in line:
        raise ValueError("Line must be a single non-empty line.")
    if line != line.strip():
        raise ValueError("Line must not have leading or trailing whitespace.")
    if not (1 <= len(line) <= 200):
        raise ValueError(f"Line length must be 1-200 chars, got {len(line)}.")
    words = line.split()
    if not (12 <= len(words) <= 17):
        raise ValueError(f"Line must be 12-17 words, got {len(words)}.")
    if _URL_RE.search(line):
        raise ValueError("Line must not contain URLs.")


def main() -> None:
    """Validate, print the line to stdout, and write entry.txt if output dir exists."""
    validate_line(LINE)
    print(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
