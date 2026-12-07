#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line performance review a houseplant would give its
caretaker to /output/entry.txt (falling back to ./output/entry.txt when
/output is not writable, e.g. during local testing).
"""

import os

LINE = (
    "Two stars. He waters me like a rumour \u2014 occasionally, "
    "and never when it matters. I survive on spite and window light."
)


def main() -> None:
    # The gate allows 1 to 199 characters; refuse to emit an invalid line.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    for outdir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    else:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
