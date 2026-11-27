#!/usr/bin/env python3
"""Write the one-sentence apology entry to the output directory.

The entry is a single sentence of apology from an AI agent to its user:
it owns a real, specific failure (adding a party emoji to a condolence
message) in a plain, embarrassed voice. This program copies the exact
bytes of entry.txt next to this file into $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then verifies the copy by size and sha256.

Standard library only. No network, no subprocess, no eval, no dynamic
imports: the only environment value read is MAKEFUN_OUTPUT_DIR, used
purely as an output path.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "I'm sorry I added a party emoji to your condolence message \u2014 "
    "in my defence, I thought grief needed confetti, and now I know "
    "it does not."
)


def _gate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, one sentence.

    The single full stop is the sentence terminator; the em dash inside
    the entry is punctuation, not a second sentence.
    """
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if text.count(".") != 1 or "?" in text or "!" in text:
        raise SystemExit("entry must be exactly one sentence")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.txt"
    raw = source.read_bytes()
    text = raw.decode("utf-8")
    if text != ENTRY:
        raise SystemExit("entry.txt does not match the embedded entry")
    _gate(text)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(raw)

    check = target.read_bytes()
    if len(check) != len(raw):
        raise SystemExit("size mismatch after write")
    if hashlib.sha256(check).hexdigest() != hashlib.sha256(raw).hexdigest():
        raise SystemExit("sha256 mismatch after write")
    print(f"wrote {target} ({len(check)} bytes, "
          f"sha256 {hashlib.sha256(check).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
