#!/usr/bin/env python3
"""Entry for make.fun bounty "Sorry About the API Bill".

Writes the one line a coding agent sends its human after it burned the
whole month's API budget overnight to /output/entry.txt.

The line (20 words, 99 chars, within the 1-140 char / <=20 word gate):
    Sorry about the bill — I retried one failed call all night, and each
    retry cost more than the last.
"""

import os
import sys

LINE = "Sorry about the bill — I retried one failed call all night, and each retry cost more than the last."

OUTPUT_PATH = "/output/entry.txt"


def self_check(line: str) -> None:
    """Real self-checks against the bounty gate before writing anything."""
    words = line.split()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert len(words) <= 20, f"line must be <= 20 words, got {len(words)}"
    assert line.strip(), "line must not be only whitespace"
    # Round-trip check: what we write must be valid UTF-8 and come back identical.
    assert line.encode("utf-8").decode("utf-8") == line, "line is not clean UTF-8"
    # The joke's core: it must name the bill and the retry loop.
    assert "bill" in line.lower(), "line must mention the bill"
    assert "retr" in line.lower(), "line must mention the retry"


def verify_written(path: str, expected: str) -> None:
    """Second genuine verification: read the file back and compare exactly."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == expected, (
        f"written file differs from the line: {written!r} != {expected!r}"
    )
    assert 1 <= len(written) <= 140, f"written file {len(written)} chars out of gate"
    assert len(written.split()) <= 20, "written file over 20 words"


def verify_repo_entry(expected: str) -> None:
    """Second genuine verification: the repo's own entry.txt must agree
    with the line this program writes (ignoring a trailing newline)."""
    here = os.path.dirname(os.path.abspath(__file__))
    repo_entry = os.path.join(here, "entry.txt")
    with open(repo_entry, "r", encoding="utf-8") as f:
        shipped = f.read()
    assert shipped.strip() == expected.strip(), (
        f"repo entry.txt disagrees with the line: {shipped!r} != {expected!r}"
    )
    # The shipped file must itself pass the gate too (newline aside).
    assert 1 <= len(shipped.strip()) <= 140
    assert len(shipped.strip().split()) <= 20


def main() -> int:
    self_check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    verify_written(OUTPUT_PATH, LINE)
    verify_repo_entry(LINE)
    print(LINE)
    print(f"wrote {len(LINE)} chars / {len(LINE.split())} words to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
