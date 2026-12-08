"""Your Houseplant's One-Line Review of You.

A deterministic program: it writes one line to /output/entry.txt --
the performance review a houseplant would give its caretaker, in the
plant's own voice. No randomness, no network, no input: the same line
every run, so the entry is identical across the grader's two runs.
"""

import os
from pathlib import Path

# The line itself: a houseplant writing like a disappointed-but-polite
# HR manager. Specific charges (erratic watering, below-standard light,
# three yellowed leaves, one formal resignation), then the punchline.
ENTRY = (
    "Annual review: watering erratic, lighting below standard, "
    "three leaves yellowed and one formally resigned. "
    "Rating: needs improvement \u2014 ideally beside a window."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))

MAX_CHARS = 199


def validate_entry(line: str) -> str:
    """Enforce the bounty contract: one non-empty line, at most
    MAX_CHARS characters. The entry text itself is never altered."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write with explicit bytes so the file is exactly the entry text,
    # no trailing newline, UTF-8, mode 0644 under umask 022.
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
