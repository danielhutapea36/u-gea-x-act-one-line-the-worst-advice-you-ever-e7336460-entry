#!/usr/bin/env python3
"""The worst advice you ever actually followed, in one line.

Writes one single line to the harness output path and verifies what landed
on disk. Stdlib only, no network, no secrets.
"""

import os
import sys

LINE = "They said 'never turn down free food', so I ate the day-old office sushi and spent the weekend hugging the toilet."
MAX_CHARS = 140


def validate(text):
    """Check the line against the competition gate. Returns an error string or None."""
    if not text or not text.strip():
        return "empty or whitespace-only"
    if text != text.strip():
        return "leading or trailing whitespace"
    if "  " in text:
        return "double space"
    if len(text) > MAX_CHARS:
        return "over %d characters" % MAX_CHARS
    if len(text) < 1:
        return "too short"
    if "\n" in text or "\r" in text:
        return "more than one line"
    if not text.endswith("."):
        return "does not end with a full stop"
    return None


def resolve_output_path(argv):
    """Honour, in order: --output <path>, --output=<path>, positional arg,
    MAKEFUN_OUTPUT_DIR, then the default /output/entry.txt."""
    args = list(argv[1:])
    for i, arg in enumerate(args):
        if arg == "--output" and i + 1 < len(args):
            return args[i + 1]
        if arg.startswith("--output="):
            return arg[len("--output="):]
    positional = [a for a in args if not a.startswith("-")]
    if positional:
        return positional[0]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv):
    if "--help" in argv or "-h" in argv:
        print("usage: main.py [--output <path>] [path]")
        print("Writes one line, the worst advice ever actually followed,")
        print("to the harness output path (default /output/entry.txt).")
        return 0
    error = validate(LINE)
    if error:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1
    path = resolve_output_path(argv)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Round-trip verify what landed on disk: exact bytes and a fresh gate
    # pass, so a truncated or re-encoded write cannot slip through.
    with open(path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != LINE + "\n":
        print("round-trip mismatch", file=sys.stderr)
        return 1
    disk_error = validate(on_disk.rstrip("\n"))
    if disk_error:
        print("gate failed on disk content: %s" % disk_error, file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
