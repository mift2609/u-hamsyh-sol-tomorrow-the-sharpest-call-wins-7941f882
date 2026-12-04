#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Deterministic, no network. Writes the call to /output/entry.txt
and prints it to stdout. Entry text must be 1-300 UTF-8 characters,
one or two sentences: a concrete SOL price prediction for tomorrow,
the market thesis behind it, and an invalidation level.
"""
import os

# The call, in parts: target, the evidence behind it, and invalidation.
TARGET = "SOL closes tomorrow near $72"
EVIDENCE = (
    "today's $62.35 capitulation wick was bought hard on 3.4x median "
    "volume, showing sellers exhausted and buyers defending the low"
)
INVALIDATION = "a daily close below $62"
CALL = f"{TARGET}: {EVIDENCE}. Invalidation: {INVALIDATION}."


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 300, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert len(sentences) == 2, f"call must be two sentences, got {len(sentences)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
