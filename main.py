"""Last Words at 1 Percent — a phone's last words at 1% battery.

Writes the entry line (129 characters, under 200) to /output/entry.txt.
"""

import os

# The phone's farewell, spoken as the battery hits 1%.
LINE = (
    "Tell the group chat I loved them. "
    "Tell my owner I died at 1% because he spent my last hour "
    "watching a video about saving battery."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the entry line, enforcing the 1-200 character gate."""
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    return LINE


def main() -> None:
    line = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
