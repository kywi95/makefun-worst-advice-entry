"""Worst Advice — entry program.

Writes one line (at most 160 characters) to /output/entry.txt,
where the bounty gate reads it. The line names who gave the
advice, what was done, and what happened, told as if it worked.
"""

import os

ENTRY = (
    "My uncle said skip the safety briefing and just nod like a pro; "
    "I nodded straight onto the wrong boat, and honestly the sunset "
    "tour was gorgeous."
)


ENTRY_CHARS = len(ENTRY)
assert ENTRY_CHARS <= 160, ENTRY_CHARS


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Worst-advice line kept within the character limit.
# The boat detour is told as a win, as required.
