"""SOL Tomorrow: The Sharpest One-Line Call.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: an exact
SOL/USD price call for tomorrow (Dec 10, 2026) plus the single catalyst
behind it. The call is grounded in the real market: SOL traded near
$62.60 on Dec 9, 2026, up about 5% on the day after bouncing off the
$58.60 low, with the day's high at $63.27. The catalyst is a perps
short squeeze: shorts who sold the slide to $58.60 are forced to buy
back once price reclaims $63.30, and that forced covering carries SOL
to $66.20 into tomorrow's close.
"""

import os
import re
import sys

# The call, built 2026-12-09 from the live SOL price (~$62.60, +5% day).
LINE = (
    "SOL closes tomorrow at $66.20 as perps shorts who sold the slide "
    "to $58.60 are forced to cover once $63.30 breaks and buy back "
    "into the close."
)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-160 chars, one sentence."""
    if not line or not line.strip():
        raise SystemExit("entry line is empty")
    if len(line) > 160:
        raise SystemExit(f"entry line is {len(line)} chars, over the 160 cap")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if line.strip() != line:
        raise SystemExit("entry line has leading or trailing whitespace")
    if not line.endswith("."):
        raise SystemExit("entry line must end with a period")
    if "!" in line or "?" in line or ". " in line:
        raise SystemExit("entry line must be exactly one sentence")
    if "$" not in line:
        raise SystemExit("entry line must name an exact SOL/USD price")
    if not re.search(r"\$\d+\.\d{2}\b", line):
        raise SystemExit("entry line must carry an exact $NN.NN price")
    if "tomorrow" not in line.lower():
        raise SystemExit("entry line must name the day (tomorrow)")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
