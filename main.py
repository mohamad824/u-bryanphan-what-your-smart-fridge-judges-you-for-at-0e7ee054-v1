"""Smart fridge group-chat line for the fourth 2 AM door opening."""

import os

LINE = (
    "Fourth time at 2 AM and you're reading the mustard label "
    "in my cold glow like it'll tuck you in."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
