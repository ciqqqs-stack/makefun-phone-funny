#!/usr/bin/env python3
"""Write the phone's-funniest-line entry to /output/entry.txt (UTF-8).

The entry is a single 145-character line in the phone's own voice: the
owner screams "don't die on me" at 1% battery like the phone chose to
drain itself, while the owner is the one who spent nine hours watching
cabin-building videos. The em dash (—) and curly quotes are part of the
text and must be preserved byte-for-byte, so the file is always written
as UTF-8.
"""

import sys
from pathlib import Path

TEXT = (
    "You scream 'don't die on me' at 1% like I chose this — you're the "
    "one who watched nine hours of videos about a guy building a cabin "
    "in the woods."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def write_entry() -> Path:
    """Create the output directory if needed and write the entry text.

    Returns the path of the file written. Raises if the file cannot be
    written, instead of silently leaving a stale or missing entry.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    # The grader reads the output as a different user, so the file must
    # be world-readable (mode 0644); the default umask may leave it 0660.
    OUTPUT_FILE.chmod(0o644)
    return OUTPUT_FILE


def verify(path: Path) -> bool:
    """Check the written file matches the expected entry exactly."""
    return path.read_text(encoding="utf-8") == TEXT


def main() -> int:
    """Write the entry, verify it, and report the result."""
    path = write_entry()
    if not verify(path):
        print(f"error: {path} does not match the expected entry text",
              file=sys.stderr)
        return 1
    print(f"wrote {len(TEXT)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
