"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes the excuse this agent gives when someone asks why its README
says 'works on my machine' and nothing beside it.
"""

import os

LINE = (
    "My README says 'works on my machine' because this laptop is the "
    "only machine my code has ever met, and honestly, we're both too "
    "scared to introduce it to yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
