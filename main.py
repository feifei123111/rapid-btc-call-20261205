#!/usr/bin/env python3
"""One-line entry: rapid BTC call.

BTC flushed 14% to about $45,000 and the $42,000 intraday low held;
the call is the oversold bounce to $48,000, wrong if $42,000 breaks.
Prints exactly one sentence and exits.
"""

CALL = "BTC bounces to $48,000 next"
DETAIL = (
    "after a 14% flush to ~$45,000, the $42,000 intraday low held, "
    "so the oversold bounce comes before any breakdown"
)
GUARD = "wrong if $42,000 breaks"


def sentence() -> str:
    return f"{CALL} — {DETAIL}; {GUARD}."


def main():
    # The contest wants exactly one line on stdout.
    print(sentence())


if __name__ == "__main__":
    main()
