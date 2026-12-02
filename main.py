"""Drama Queen Houseplant entry: write the chosen line to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 140 characters, not only whitespace.
This program writes one fixed line, then reads it back and checks the gate
before exiting, so a bad edit fails loudly instead of scoring zero.
"""

import os

LINE = (
    "No water in nineteen days \u2014 put me on the curb with a sign: "
    '"Free plant. Previous owner was purely decorative."'
)

OUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back does not match the entry line")
    check_gate(written)


if __name__ == "__main__":
    main()
