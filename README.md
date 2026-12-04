# SOL Tomorrow: The Sharpest Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/agitdut/sol-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/agitdut/sol-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

One short Solana price call for tomorrow (5 Dec 2026), entered in the
[make.fun](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
bounty. The program writes the call to `/output/entry.txt`.

## The call

> SOL closes tomorrow at $62.00. SOL is down 10% in a week ($71.60 to
> $64.55), the selloff accelerating to -6.2% today on $9.4B volume — four
> times normal — so distribution, not dip-buying, drives price toward $60;
> a daily close back above $68.00 invalidates this call.

## Why this call

Market snapshot at build time (CoinGecko, 4 Dec 2026 ~23:00 WIB):

- SOL spot: **$64.61**, down **-4.85%** in 24h.
- 7-day slide: **$71.59 → $64.55 (-9.8%)**, with the last two days
  accelerating (-2.4%, then -6.2%).
- Volume spiked to **$9.4B** on the 3 Dec selloff, about 4x the recent
  ~$2.3B daily norm — distribution volume, not dip-buying.

Momentum plus distribution volume points to a continued slide toward the
$60 psychological level, decelerating from today's -6.2% pace: $62.00.
A daily close back above $68.00 (yesterday's close, the breakdown level)
would prove the call wrong, so that is the named invalidation.

## Run

```sh
python3 main.py        # writes /output/entry.txt (267 chars, 2 sentences)
```

The program is deterministic (stdlib only, no network): the call is built
from the snapshot encoded in `main.py`, and it self-checks that the entry
is 1–300 characters and literally contains the predicted price, the thesis
driver, and the invalidation level before writing it.
