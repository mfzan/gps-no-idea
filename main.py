#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - make.fun entry.

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt.

The joke is a single line in the navigation unit's own calm, cheerful
register: the classic arrival announcement, with the punchline that
the GPS itself has no idea where "here" is.
"""

import os

JOKE = "You have arrived at your destination. I have absolutely no idea where that is."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate_entry(line: str) -> str:
    """Guard the one-line contract: exactly one non-empty line, no
    embedded newline. The joke text itself is never altered here."""
    text = line.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    line = validate_entry(JOKE)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
