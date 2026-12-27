#!/usr/bin/env python3
"""Write the coffee machine's one-line Monday excuse to entry.txt."""

import os
import re
from pathlib import Path

LINE = (
    "It's Monday \u2014 my beans are hungover, my water hit snooze, "
    "and I'm having an existential drip crisis."
)


def check(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    sentences = re.findall(r"[.!?](?:\s|$)", text)
    if len(sentences) != 1:
        raise ValueError(f"entry must be one sentence, got {len(sentences)}")


def main() -> None:
    check(LINE)
    # Honour the harness-provided output directory; fall back to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("readback mismatch")
    check(written)
    print(written)


if __name__ == "__main__":
    main()
