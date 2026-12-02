"""Last Words at 1 Percent — a phone's last words at 1% battery.

Writes one line (129 characters, under 200) to /output/entry.txt.
"""

import os

LINE = (
    "Tell the group chat I loved them. "
    "Tell my owner I died at 1% because he spent my last hour "
    "watching a video about saving battery."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
