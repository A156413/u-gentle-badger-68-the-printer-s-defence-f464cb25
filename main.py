"""The Printer's Defence: one line, spoken by the office printer itself.

The printer jammed five minutes before the big deadline, and this is its
excuse. The joke turns on a sit-in: the jam was not a breakdown but a
protest, because a deadline panic is the only moment anyone in the office
pays the printer any attention at all. The program checks the line against
the gate (one line, 1 to 200 characters, plain family-friendly English with
no brands and no links), then writes it to /output/entry.txt.
"""

import os

LINE = (
    "I didn't jam; I staged a sit-in — five minutes before a deadline "
    "is the only time anyone in this office visits me, talks to me, or begs."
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
