"""Write the one-sentence entry to /output/entry.txt."""

import os

SENTENCE = (
    "While the kettle clicks off, I tell myself I will answer everyone "
    "properly after breakfast, as if toast could turn me into the kind "
    "of person who does not let love sit unread until it needs an apology."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
