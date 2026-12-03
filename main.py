#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one-line sales pitch.

Contest: u-azazex-sell-sunscreen-to-a-vampire-77171bae.
The line sells SPF 50 to a vampire: one concrete, vampire-specific
payoff (noon after 400 years) with the twist landing on the last word.
"""

from __future__ import annotations

import hashlib
import pathlib
import sys

PITCH = (
    "SPF 50, $9.99: one coat at dawn, and the vampire who hasn't seen "
    "noon in 400 years can finally return a library book 398 years overdue."
)

DESTINATION = pathlib.Path("/tmp/sunscreen-vampire-entry.txt")
CHAR_CAP = 199
EXPECTED_SHA256 = (
    "ef1dfa9375b2e47128bd55da5f01b32653498ade15667b72490688b7215765f6"
)


def vet_pitch(text: str) -> list[str]:
    """Return a list of problems with the pitch; empty means it passes."""
    problems: list[str] = []
    if not text:
        problems.append("pitch is empty")
    if len(text) > CHAR_CAP:
        problems.append(f"pitch is {len(text)} chars, cap is {CHAR_CAP}")
    if text != text.strip():
        problems.append("pitch has leading or trailing whitespace")
    if text.encode("utf-8").decode("utf-8") != text:
        problems.append("pitch is not clean UTF-8")
    if hashlib.sha256(text.encode("utf-8")).hexdigest() != EXPECTED_SHA256:
        problems.append("pitch digest does not match the locked entry")
    return problems


def vet_sales_beats(text: str) -> list[str]:
    """The pitch must actually sell: SPF + price present, ends on a beat."""
    problems: list[str] = []
    for must_have in ("SPF 50", "$9.99"):
        if must_have not in text:
            problems.append(f"pitch lost its selling detail {must_have!r}")
    if not text.endswith("."):
        problems.append("pitch does not end with a full stop")
    if "  " in text:
        problems.append("pitch has a double space")
    return problems


def main() -> int:
    problems = vet_pitch(PITCH) + vet_sales_beats(PITCH)
    if problems:
        for problem in problems:
            print(f"SELF-CHECK FAILED: {problem}", file=sys.stderr)
        return 1
    DESTINATION.write_bytes(PITCH.encode("utf-8"))
    reread = DESTINATION.read_bytes().decode("utf-8")
    if reread != PITCH:
        print("SELF-CHECK FAILED: round-trip mismatch", file=sys.stderr)
        return 1
    print(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
