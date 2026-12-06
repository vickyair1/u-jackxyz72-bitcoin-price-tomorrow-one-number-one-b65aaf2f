"""One-number Bitcoin call for the Binance BTC/USDT midnight UTC daily close.

Writes a single short text: one exact price plus one sentence of reasoning.
The call is anchored to the live tape at build time (spot, session VWAP and
the day's high on Binance BTCUSDT) with a modest short-covering drift: the
crash was futures-led forced selling, spot barely sold, and no spot ETF
flow print lands until Monday, so Sunday's thin book drifts up off the
higher low rather than retesting the capitulation wick.
"""

import os

ENTRY_TEXT = (
    "BTC/USDT closes at $46,485 at midnight UTC. "
    "The futures-led liquidation cascade is spent and spot barely sold, "
    "so with no ETF print until Monday, short covering drifts price off "
    "today's higher low toward Friday's breakdown shelf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
