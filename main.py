"""Write the entry line for the phone-battery bounty."""

import os

ENTRY_LINE = (
    "3% left. You gave 47 minutes to fridge-restock videos, then decided "
    "the charger six feet away was 'too far.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
