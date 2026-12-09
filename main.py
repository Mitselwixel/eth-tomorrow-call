#!/usr/bin/env python3
"""Write a single concrete ETH price call for the next trading day."""

import os

CALL = (
    "ETH closes lower tomorrow, Dec 10, at $1,372, extending a 14% drop "
    "from $1,435 under $1,466 resistance, as today's expected 25bp Fed "
    "hike with hawkish dots precedes November CPI next morning; "
    "invalidated by a daily close above $1,467.20."
)


def main() -> None:
    assert 1 <= len(CALL) <= 240, "call must fit the 240-character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(CALL + "\n")


if __name__ == "__main__":
    main()
