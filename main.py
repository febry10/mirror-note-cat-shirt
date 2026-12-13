#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one short bathroom-mirror note: the single line a person would
actually stick on a bathroom mirror for their partner to find in the
morning. One concrete domestic detail, deadpan, warm: the cat slept on
the clean shirt, and someone cared enough to lint-roll it. Twice.

Standard library only, no network, no input files.
"""

import os
import sys

NOTE = "The cat slept on your clean shirt again. I lint-rolled it. Twice."

MAX_CHARS = 140


def main():
    text = NOTE
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"note is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("note is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("note must be a single line (no line breaks)")

    destinations = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and env_dir not in destinations:
        destinations.append(env_dir)

    data = text.encode("utf-8")
    written = []
    for out_dir in destinations:
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            with open(out_path, "wb") as fh:
                fh.write(data)
            with open(out_path, "rb") as fh:
                if fh.read() != data:
                    raise SystemExit(f"copy at {out_path} does not match")
            written.append(out_path)
        except OSError as exc:
            if out_dir == "/output" and env_dir:
                continue  # local run without /output; env dir is the target
            raise SystemExit(f"cannot write to {out_dir}: {exc}") from exc

    if not written:
        raise SystemExit("no output directory was writable")
    print(f"wrote {', '.join(written)} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
