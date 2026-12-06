"""Write the single-line entry for The Pettiest Line a Program Ever Delivered."""

import os

LINE = (
    "It let me type a 2,000-word complaint, then cleared the form "
    "to tell me my session had expired for inactivity."
)
LIMIT = 140


def main() -> None:
    if not LINE.strip() or "\n" in LINE or len(LINE) > LIMIT:
        raise ValueError(f"entry must be one line of 1..{LIMIT} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
