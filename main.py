"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one short forecast to /output/entry.txt (1-280 chars, UTF-8).
Pure stdlib, deterministic: no network, no randomness, no input files.

Call: BTC closes at $45,000 (Binance BTC/USDT daily close, 00:00 UTC
7 Dec 2026 - the close of 6 Dec).
Context at build time (5 Dec 2026, ~23:42 WIB, CoinGecko): BTC $42,583,
down 16.0% in 24h - a sharp crash day, Bitcoin near a ~2-year low.
Reasoning: after a -16% capitulation day, dip buyers defend the day's
low and short-covering lifts price back to the breakdown level. The
text names exactly ONE dollar figure ($45,000) so the call is
unambiguous: the defended low and the breakdown level are named as
levels, not as competing prices.
"""

import os

FORECAST = (
    "Bitcoin closes at $45,000. After a 16% capitulation day, dip buyers "
    "defend the day's low and short-covering lifts price back to the "
    "breakdown level."
)


def verify() -> None:
    """Re-read the written file and confirm it holds the call."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert "$45,000" in text, "entry must name the $45,000 call"
    assert text.count("$") == 1, "entry must name exactly one price"
    assert "16%" in text, "entry must name the 16% capitulation day"
    assert "breakdown level" in text, "entry must name the breakdown level"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    print(f"Verified /output/entry.txt: {len(text)} chars, call $45,000 present")


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
    verify()


if __name__ == "__main__":
    main()
