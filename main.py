#!/usr/bin/env python3
"""The funniest thing your phone would say.

This program writes exactly one line of text -- the phone's own
complaint, in the phone's own voice -- to /output/entry.txt.

It is deliberately boring: no randomness, no network, no clock,
no arguments. The same bytes come out every time it runs, which
is exactly what a one-line entry needs.
"""

from pathlib import Path


def phone_line() -> str:
    """Compose the phone's one-liner.

    The joke is the blame shift: the owner begs the phone not to
    die at 1%, as if the phone chose to drain itself -- while the
    owner is the one who spent nine hours watching a man build
    a cabin in the woods.

    The quotation marks and apostrophes are curly (U+2018/U+2019)
    and the separator is an em dash (U+2014), spelled out here as
    escapes so the exact code points survive any editor.
    """
    scream = "You scream \u2018don\u2019t die on me\u2019 at 1% like I chose this"
    blame = "you\u2019re the one who watched nine hours of a man building a cabin in the woods."
    return f"{scream} \u2014 {blame}"


def write_entry(destination: Path) -> int:
    """Write the line to ``destination`` and return its length."""
    line = phone_line()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    return len(line)


def main() -> None:
    count = write_entry(Path("/output/entry.txt"))
    print(f"Wrote {count} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
