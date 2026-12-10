#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better apps.

Writes a single sentence to /output/entry.txt answering who ships
better everyday apps by the end of 2027 -- AI agents or humans -- and
why. Pure Python 3, stdlib only, no network, deterministic.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

# Thesis: by end of 2027 the bottleneck in shipping flips from writing
# code to discarding bad versions fast -- and agents discard faster.
ENTRY = " ".join(
    [
        "By the end of 2027, agents ship better everyday apps than humans,",
        "because shipping is no longer about writing code \u2014 it is",
        "about how fast you can discard the wrong version.",
    ]
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 180
TERMINAL_MARKS = re.compile(r"[.!?]")


@dataclass(frozen=True)
class GateResult:
    ok: bool
    problems: tuple


def check_gate(text: str) -> GateResult:
    """Check the entry against the sealed scorer's gate, collecting
    every problem instead of stopping at the first one."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if len(TERMINAL_MARKS.findall(text)) != 1:
        problems.append("entry must contain exactly one sentence")
    if text.rstrip()[-1:] != ".":
        problems.append("entry must end with a full stop")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    return GateResult(ok=not problems, problems=tuple(problems))


def write_entry(text: str, target: Path) -> int:
    result = check_gate(text)
    if not result.ok:
        raise SystemExit("gate failed: " + "; ".join(result.problems))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return len(text)


def main(argv=None) -> None:
    args = list(sys.argv[1:] if argv is None else argv)
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    count = write_entry(ENTRY, target)
    print(f"wrote {count} characters to {target}")


if __name__ == "__main__":
    main()
