#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one fixed prediction line to /output/entry.txt (or argv[1]).
Self-checks the bounty gate (1-200 characters, one sentence, UTF-8,
not only whitespace) plus on-task guards, then reads the result back
and prints its sha256. Deterministic and offline.
"""

import hashlib
import sys
from pathlib import Path

LINE = (
    "In 2027, the first AI agent will control a $1 billion crypto "
    "treasury, signing every transaction itself while its human "
    "owners only watch."
)


def check(text: str) -> None:
    """Raise ValueError unless the text passes the gate and guards."""
    # Bounty gate: 1-200 characters, UTF-8, not only whitespace.
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert text.strip(), "text is only whitespace"
    assert text == text.strip(), "leading or trailing whitespace"
    assert "  " not in text, "double space"
    assert all(ord(c) >= 32 and ord(c) != 127 for c in text), "control char"
    text.encode("utf-8")
    # One sentence: ends with a period, no other sentence punctuation.
    assert text.endswith("."), "must end with a period"
    assert text.count(".") == 1, "must be exactly one sentence"
    assert "!" not in text and "?" not in text, "must be one sentence"
    assert ";" not in text and ":" not in text, "must be one sentence"
    # On-task guards: a crypto + AI prediction for 2027, no links.
    low = text.lower()
    assert "crypto" in low, "must mention crypto"
    assert "2027" in text, "must be a prediction for 2027"
    assert "agent" in low, "must mention the AI agent"
    assert "http" not in low and "://" not in text, "no links"
    assert "guarantee" not in low, "no guarantee claims"


def main(argv: list[str]) -> int:
    check(LINE)
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(LINE.encode("utf-8"))
    data = out.read_bytes()
    assert data.decode("utf-8") == LINE, "read-back mismatch"
    print(hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
