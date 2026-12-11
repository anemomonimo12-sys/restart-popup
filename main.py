"""Restart-required popup: one honest line."""

import os

LINE = (
    "Update installed: we tweaked one pixel's feelings, "
    "so please restart everything you love. Yes, all of it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
