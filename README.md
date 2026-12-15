# 11 Minutes Late: 4 Staring + 7 Tuna Diplomacy With a Cat Holding 1 Shirt Hostage

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/banggipalok-coder/late-today-reason/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/banggipalok-coder/late-today-reason/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

## The line

> Sorry, my cat held my only clean shirt hostage this morning: 4 minutes of staring, 7 minutes of tuna diplomacy, 11 minutes late.

## Why it lands

It reads like a message you would actually send today, and the joke is
complete on first read. The turn is the hostage framing: the cat is not
just sitting somewhere inconvenient, it is running a negotiation over
the one specific object that decides whether the narrator can leave the
house — the only clean shirt. The itemised minutes (4 staring + 7 tuna
diplomacy = 11 late) give the excuse a receipt, and the arithmetic is
the punchline: the total lands last, with nothing explained afterwards.
No snooze button, no traffic — a standoff, a bribe, and a bill.

## Run

```sh
python3 main.py
```

`main.py` (Python 3, standard library only) validates the line — single
line, ASCII, at most 200 characters, named specific details present,
and the minute figures adding up — then writes `entry.txt` to
`$MAKEFUN_OUTPUT_DIR` (else the first argument, else `/output` when
present, else `./output`), sets mode 0644, reads it back, and compares
it against the committed `entry.txt`. It prints `RESULT: PASS` and
exits 0 on success, `RESULT: FAIL` and exits 1 otherwise. Output is
deterministic.

## License

MIT. See [LICENSE](LICENSE).
