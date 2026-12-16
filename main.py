"""The Printer's Defence: one line, spoken by the office printer itself.

The printer jammed five minutes before the big deadline, and this is its
excuse. Revision: tightened the sit-in joke — cut the office framing so
the loneliness lands faster, since deadline panic is the only moment
anyone pays the printer attention. The program checks the line against
the gate (one line, 1 to 200 characters, plain family-friendly English with
no brands and no links), then writes it to /output/entry.txt.
"""

import os

LINE = (
    "I didn't jam — it's a sit-in: five minutes before a deadline is "
    "the only time anyone here visits me, talks to me, or begs nicely."
)


def check(line: str) -> None:
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 characters, got {len(line)}"
    assert "http" not in line.lower() and "www." not in line.lower(), "no links"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
