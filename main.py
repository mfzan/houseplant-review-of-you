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


def main() -> None:
    if not (1 <= len(ENTRY) <= 199):
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-199")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write with explicit bytes so the file is exactly the entry text,
    # no trailing newline, UTF-8, mode 0644 under umask 022.
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
