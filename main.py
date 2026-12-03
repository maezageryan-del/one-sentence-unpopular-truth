#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry program.

Writes a single brutally honest sentence to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).

The sentence (80 chars, one sentence, plain words, no trailing newline
so the file is byte-minimal — the bounty tie-break prefers fewer bytes):
    Nobody cancels a free trial on time; the whole business model is counting on it.
"""
import os

ENTRY = "Nobody cancels a free trial on time; the whole business model is counting on it."


def main():
    # Gate self-check, mirroring the bounty gate: UTF-8, 1-200 chars,
    # exactly one sentence, not only whitespace. Fail loudly instead
    # of writing an entry the sealed scorer would refuse.
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 chars"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "not exactly one sentence"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exact bytes, no trailing newline: the gate counts 1-200 chars and
    # the ranking tie-break prefers the smaller text.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
