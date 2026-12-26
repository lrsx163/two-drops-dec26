"""Write the passive-aggressive coffee machine note to /output/entry.txt."""

import os

# The entry itself: one hilariously polite line, kept exactly as entered.
NOTE = (
    "Thank you for the two drops\u2014I've framed them as a memorial "
    "to the full pot you enjoyed and the refill you bravely declined."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
