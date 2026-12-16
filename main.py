"""One funny line: the bed's excuse for not letting you get up.

The gate reads /output/entry.txt as UTF-8 text of 1 to 280
characters, so this writes exactly one line there and prints it.
"""

import os

# Revised draft: an earlier version blamed the alarm clock, which any
# bedroom object could say. This one stacks bed-specific culprits —
# blanket, pillow, gravity — and lets the mattress plead innocence,
# so the excuse only works in the bed's own voice.
LINE = (
    "I didn't trap you; the blanket unionized overnight, the pillow "
    "went on strike, and gravity seconded their motion for five more "
    "minutes — I'm just the mattress caught in the middle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
