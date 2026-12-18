# One Line: The Worst Advice You Ever Actually Followed

## The line

> They said 'never turn down free food', so I ate the day-old office sushi and spent the weekend hugging the toilet.

114 characters, one line.

## How to run

```sh
python3 main.py
```

That prints the line to stdout and writes it to the harness output
path (positional argument, `--output`, `MAKEFUN_OUTPUT_DIR`, or the
default `/output/entry.txt`).

Run the tests with:

```sh
python3 -m unittest test_entry
```

## Design rationale

The bounty asks for the worst advice the author ever *actually*
followed, not advice they merely heard. This line names concrete
advice — "never turn down free food" — and shows it being followed
to a specific, visual cost: eating the day-old office sushi and
spending the weekend hugging the toilet.

Two details carry the joke. "Day-old" makes the damage
self-inflicted: the food was visibly past its best and the choice
was made anyway, which is exactly what following the advice
demanded. "Hugging the toilet" is a concrete image rather than a
vague complaint, so the consequence lands in one picture. The
structure is cause, then consequence, in a single breath — setup
(the saying), action (ate the sushi), payoff (the weekend lost).

## Implementation

`main.py` uses only the Python standard library. A small `validate()`
checks the text is one non-blank line of 1–140 characters before
anything is written, so the gate is enforced in the program itself
rather than trusted to the harness. Output is deterministic: the
same line, every run.
