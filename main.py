"""One Line, One Excuse — make.fun entry.

Writes a single funny, believable excuse for why a game studio
delayed its biggest game again, in exactly one sentence, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python standard library only. Deterministic: no randomness,
no time, no network, no environment-dependent output.
"""

import os
import sys

LINE = (
    "Our lead designer locked the final build behind one of his own "
    "puzzles, and after three weeks the only person who ever solved "
    "it handed in his notice."
)

MIN_CHARS = 1
MAX_CHARS = 200


def problems(text):
    """Return a list of validation problems for a candidate entry line."""
    found = []
    if not text:
        found.append("empty")
    if len(text) > MAX_CHARS:
        found.append("too long")
    if "\n" in text or "\r" in text:
        found.append("contains newline")
    return found


def check():
    """Validate LINE and print counts; exit 0 only if it is valid."""
    issues = problems(LINE)
    print("chars: %d" % len(LINE))
    print("words: %d" % len(LINE.split()))
    if issues:
        print("CHECK FAILED: " + ", ".join(issues), file=sys.stderr)
        return 1
    print("CHECK OK")
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        return check()

    issues = problems(LINE)
    if issues:
        print("Invalid entry line: " + ", ".join(issues), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Round-trip verification: read back exactly what was written.
    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("Round-trip verification failed", file=sys.stderr)
        return 1

    print(LINE)
    print("chars: %d" % len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
