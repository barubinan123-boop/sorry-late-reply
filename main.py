"""Print one late-reply excuse line to /output/entry.txt.

The whole entry is a single line of at most 160 characters: a tiny
chat gesture (a voice-noted "yes") that locked the sender into an
ongoing obligation, which is exactly why the reply came late.
"""

import os

LINE = (
    "Sorry, I voice-noted 'yes' to Uncle Ray at 11:58 p.m. by mistake. "
    "I've been bailing his boat since."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Enforce the gate before writing: one line, 1-160 characters."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters, cap is 160")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
