"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line (at most 180 characters) to /output/entry.txt:
one exact lowest-price call for SOL in USD, with the concrete
levels behind it. No range, no hedge.
"""

import os

# Market read at build time (2026-12-09, about 02:16 UTC):
# SOL near $59.69, session high $61.16, recent lows $58.54-$58.68,
# down roughly 14% on the week. The call: the third test of the
# $58.54 shelf breaks it, and the washout low prints at $57.86.
LINE = (
    "$57.86 is SOL's low in the next 24 hours: $61.16 capped the "
    "bounce, the $58.54 shelf is on its third test in a -14% week, "
    "and the third tap breaks it."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line and line.startswith("$57.86")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
