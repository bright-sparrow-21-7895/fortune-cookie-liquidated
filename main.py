"""Write one fortune-cookie line for a liquidated crypto trader.

The line is a single fortune, at most 20 words and 160 characters,
in the cookie's oracular voice, with the joke landing on the loss.
It is printed to /output/entry.txt for the make.fun gate to check.
"""

from pathlib import Path

ENTRY = "You will soon meet a tall, dark stranger: your margin call, dressed as opportunity."


def main() -> None:
    words = ENTRY.split()
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-160")
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words, must be at most 20")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
