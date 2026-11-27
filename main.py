#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Writes one line (1-199 characters) to /output/entry.txt.
Deterministic: fixed string, no randomness, no network, no input.
"""
import os

ENTRY = "Mom, can you bring a pastor to dinner? He can bless the lasagna."
# 64 characters, one line, no trailing newline in entry.txt (gate: 1-199 chars).

MAX_CHARS = 199  # gate: entry.txt must be 1-199 characters, UTF-8, not only whitespace

def main():
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of 1-{MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and the judge
    # reads the file exactly as submitted.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify: the file on disk must be exactly the entry,
    # byte for byte, with no added newline or encoding change.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY after write"

if __name__ == "__main__":
    main()
