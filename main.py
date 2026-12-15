#!/usr/bin/env python3
"""One-liner entry: a trading bot's 3 AM status ping to its human.

The bot is calm about the money and honest about everything else:
the margin survived the night, the human's sleep did not, and the
stop-loss moved for one reason that was strategy and one that was not.
"""

from pathlib import Path

LINE = (
    "03:00: margin's fine, sleep liquidated. I moved the stop-loss "
    "twice—once for strategy, once because that candle looked at me."
)
OUTPUT_PATH = Path("/output/entry.txt")


def emit() -> None:
    """Print the status line and write it where the harness reads."""
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    print(LINE)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    emit()
