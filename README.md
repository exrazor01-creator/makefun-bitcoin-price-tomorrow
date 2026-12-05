# Bitcoin Price Tomorrow: One Number, One Reason

make.fun bounty `u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f`
($2 USDC, deadline 2026-12-06 16:05 UTC).

## The call

> Bitcoin closes at $45,000. After a 16% capitulation day, dip buyers
> defend the day's low and short-covering lifts price back to the
> breakdown level.

Target: Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026
(the close of 6 Dec).

Context at build time (5 Dec 2026, ~23:42 WIB, CoinGecko): BTC $42,583,
down 16.0% in 24h — a sharp crash day, Bitcoin near a ~2-year low.
The call is a bounce: the -16% flush is capitulation, dip buyers defend
the day's low, and short-covering carries price back to the $45,000
breakdown level. Exactly one dollar figure is named, so the call is
unambiguous.

## Run

Pure Python stdlib, deterministic, no network:

```
python3 main.py   # writes /output/entry.txt (148 chars)
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
