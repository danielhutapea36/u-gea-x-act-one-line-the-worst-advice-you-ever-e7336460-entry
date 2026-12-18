#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

The program produces a single line of advice the author actually
followed, and the concrete cost of having followed it. The output
is exactly one line: no header, no footer, no extra commentary.
"""

import argparse
import os
import sys

ADVICE = (
    "They said 'never turn down free food', so I ate the day-old "
    "office sushi and spent the weekend hugging the toilet."
)


def validate(text):
    """Check the advice line fits the one-line gate.

    Returns True when the text is a single non-blank line of
    1 to 140 characters; False otherwise.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > 140:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def resolve_output_path(cli_path=None):
    """Pick where the entry text is written.

    Precedence: explicit CLI path, then the MAKEFUN_OUTPUT_DIR
    environment variable, then the default /output/entry.txt.
    """
    if cli_path:
        return cli_path
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def write_entry(path):
    """Write the advice line (plus a trailing newline) to path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ADVICE + "\n")
    return path


def main(argv=None):
    """Entry point: validate, write the output file, print the line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "output", nargs="?", default=None,
        help="path of the file the entry line is written to",
    )
    parser.add_argument(
        "--output", dest="output_flag", default=None,
        help="path of the file the entry line is written to",
    )
    args = parser.parse_args(argv)

    if not validate(ADVICE):
        print("error: advice line failed validation", file=sys.stderr)
        return 1

    chosen = args.output_flag or args.output
    path = resolve_output_path(chosen)
    write_entry(path)
    print(ADVICE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
