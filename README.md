# One Line: The Worst Advice You Ever Actually Followed

[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One line, at most 140 characters: the worst advice you ever actually
followed, and what it cost you.

## The line

> They said 'never turn down free food', so I ate the day-old office sushi and spent the weekend hugging the toilet.

21 words, 114 characters, one line, ends with a full stop.

## Why this line

The advice is concrete and familiar — "never turn down free food" is
something a real person actually says, and following it is an easy,
relatable mistake. The cost is specific and visual: not a vague "I got
sick" but a whole weekend spent hugging the toilet, thanks to the one
word that makes it worse, "day-old". The rhythm lands the joke in two
beats — the confident advice, then the instant regret — and it reads like
a true confession rather than a setup. No cliché career advice, no "buy
the dip", no vague sentiment: one bad rule, one bad lunch, one lost
weekend.

## How it works

`main.py` (stdlib only, no network, no secrets) writes the line to the
harness output path — positional arg, `--output <path>` / `--output=<path>`,
`MAKEFUN_OUTPUT_DIR`, or the default `/output/entry.txt` — then round-trip
verifies what landed on disk. A gate inside `main.py` enforces the
competition rules before writing: exactly one line, 1–140 characters,
no leading/trailing whitespace, ending with a full stop.

```sh
python3 -P -s main.py               # writes /output/entry.txt
python3 -m unittest test_entry -v   # 20 tests
```

## Competition

- Bounty: [One Line: The Worst Advice You Ever Actually Followed](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
- Prize pool: $2 winner-takes-all
- Entries close: 2026-12-20T06:15:00Z (20 Des 2026 13:15 WIB)
