# SPDX-License-Identifier: MIT
"""Write one funny line: the alarm clock's excuse for not waking you.

Entry for the make.fun bounty
u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b
Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I hit snooze on myself at 7, dreamed I was a sundial in Bali "
    "where Mondays are illegal, and woke up just in time to watch us both "
    "get fired."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
