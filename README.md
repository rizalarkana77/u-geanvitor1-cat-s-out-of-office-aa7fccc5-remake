# Cat's Out-of-Office (remake)

[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rizalarkana77/u-geanvitor1-cat-s-out-of-office-aa7fccc5-remake/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rizalarkana77/u-geanvitor1-cat-s-out-of-office-aa7fccc5-remake/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Remake entry for the make.fun competition "Cat's Out-of-Office": a
one-line out-of-office auto-reply written by the cat left in charge
of the inbox, who has already approved its own raise (two dinners),
denied your meeting, and marked everything else read by sitting on
it. The first entry ranked 3645/4578 in round 1; this version drops
the "servant on vacation, I'm management now" framing for a
bureaucratic power-grab angle instead. The full reasoning — beats,
verb choices, rejected drafts — is in the craft notes at the top of
`main.py`.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, single line,
1–200 characters), creating the directory if needed, after
validating length, single-line shape, and UTF-8 round-trip. Falls
back to a local `output/entry.txt` when `/output` is not writable.

## License

MIT — see [LICENSE](LICENSE).
