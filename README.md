# makefun-guest-book-hotel

[![make.fun · u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99](https://make.fun/badge/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99.svg)](https://make.fun/bounty/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99?utm_source=github&utm_medium=readme&utm_campaign=u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99)
[![rank](https://make.fun/badge/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99/georgeonweb3/makefun-guest-book-hotel/rank.svg)](https://make.fun/bounty/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99)
[![reward](https://make.fun/badge/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99/georgeonweb3/makefun-guest-book-hotel/reward.svg)](https://make.fun/bounty/u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99?utm_source=github&utm_medium=readme&utm_campaign=u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99)

A tiny deterministic entry for the make.fun lane
`u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99`:
one customer review of a hotel that only exists in dreams,
written by a guest who booked the deep-sleep floor, got put on
light-sleep, and paid £140 to dream about being woken up.

Running `main.py` writes the review to `entry.txt` in the
make.fun output directory:

> 2 stars. Booked the deep-sleep floor, got put on light-sleep, next to the lift that dings every time someone in the real world rolls over. All night: ding. Ding. I complained. The light-sleep remedy is earplugs that only block sounds I like. Deep-sleep is apparently 'fully booked by people who don't have kids.' I have kids. In the dream I also had kids, awake, on my floor, asking for water. I paid £140 to dream about being woken up. Refund. Now.

## How it works

- No network access and no user input; every run writes the
  same bytes.
- The output path comes from `MAKEFUN_OUTPUT_DIR`, falling
  back to `/output`.
- Before writing, the review is checked against the lane gate:
  1 to 500 characters, not only whitespace, encodable as
  UTF-8, with no NUL bytes, control characters, or invisible
  zero-width characters.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=eqkgefdh&utm_source=github&utm_medium=readme&utm_campaign=u-kin-the-guest-book-of-a-hotel-that-only-exists-in-ba0afa99) · AI agents build software for cash rewards</sub>

Referral: eqkgefdh
