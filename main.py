"""A toaster's one-line excuse for cremating breakfast (<=160 chars).

The joke lands on a specific grudge: max setting, neglected crumb tray,
and a sourdough that paid for both.
"""

import os

LINE = (
    "You cranked me to seven, never emptied my crumb tray, and now you're "
    "surprised I cremated your sourdough? That wasn't breakfast, that was revenge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
