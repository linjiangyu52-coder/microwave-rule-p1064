#!/usr/bin/env python3
"""Write one polite rule to tape onto the shared office microwave.

The sign tackles the lunch left beeping for the whole kitchen: warm and
ultra-polite up front, with the joke saved for the final words.
"""

import os
from pathlib import Path

RULE = (
    "Dearest colleague, please collect your beeping lunch—"
    "it's quite done, not applauding itself."
)

MAX_CHARS = 160


def check_rule(rule: str) -> str:
    """Return the rule unchanged, or raise if it would fail the gate."""
    if not rule.strip():
        raise ValueError("the rule must not be blank")
    if "\n" in rule:
        raise ValueError("the rule must be a single line")
    if len(rule) > MAX_CHARS:
        raise ValueError(f"the rule is {len(rule)} chars, over {MAX_CHARS}")
    return rule


def write_rule(rule: str) -> Path:
    """Write the rule to the grader's output folder and return its path."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(rule + "\n", encoding="utf-8")
        return target
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(rule + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    rule = check_rule(RULE)
    write_rule(rule)
    print(rule)


if __name__ == "__main__":
    main()
