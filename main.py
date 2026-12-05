#!/usr/bin/env python3
"""ETH tomorrow price call for make.fun.

Prints exactly one line: a sharp ETH price call for tomorrow (2026-12-06)
plus one short reason. Deterministic: no network, no clock, no randomness,
no file reads. Also writes the same line to the scorer's entry file
(<MAKEFUN_OUTPUT_DIR or /output>/entry.txt) so the entry can be judged.
"""

import os

PRICE_USD = 1387

REASON = (
    "after today's flush to $1,243, ETH holds the $1,300 support "
    "and bounces modestly into tomorrow"
)

MAX_LINE_CHARS = 280


def build_call() -> str:
    """Compose the single output line: price call plus one short reason."""
    reason = REASON[0].upper() + REASON[1:]  # capitalise first letter only
    line = f"ETH tomorrow: ${PRICE_USD:,}. {reason}."
    return line


def validate(line: str) -> None:
    """Guard the output contract: one short line, one plausible price."""
    if "\n" in line or len(line) > MAX_LINE_CHARS:
        raise ValueError("call must be a single line under 280 characters")
    if not (1000 <= PRICE_USD <= 2000):
        raise ValueError("price call outside the plausible band")


def write_entry(line: str) -> str:
    """Write the call line to the scorer's entry file and return its path.

    The competition kit requires the entry text at
    <MAKEFUN_OUTPUT_DIR or /output>/entry.txt, UTF-8, 1 to 600 characters.
    Writing happens last and never blocks the stdout print: if the
    directory cannot be created or written, the line is still printed
    and the program still exits 0.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    explicit = out_dir is not None
    if not explicit:
        out_dir = "/output"
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local runs without MAKEFUN_OUTPUT_DIR set: the default /output
        # may not exist or be writable; printing the line is still the
        # useful behaviour and the program must still exit 0.
        if explicit:
            raise
    return path


def main() -> None:
    line = build_call()
    validate(line)
    print(line)
    write_entry(line)


if __name__ == "__main__":
    main()
