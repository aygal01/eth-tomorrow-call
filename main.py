#!/usr/bin/env python3
"""ETH tomorrow price call for make.fun.

Prints exactly one line: a sharp ETH price call for tomorrow (2026-12-06)
plus one short reason. Deterministic: no network, no clock, no randomness,
no file reads.
"""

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


def main() -> None:
    line = build_call()
    validate(line)
    print(line)


if __name__ == "__main__":
    main()
