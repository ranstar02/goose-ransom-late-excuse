"""Goose Ransom — Funniest Late Excuse (make.fun entry).

Writes one sentence — an excuse for arriving late to a meeting —
to the output path from ENTRY_OUTPUT (default /output/entry.txt).
The excuse is validated before writing: it must be 1-199 characters
long and exactly one sentence (a single sentence-ending period).
Stdlib only, no network, deterministic.
"""

import os
import sys
from pathlib import Path

EXCUSE = "Sorry I'm late \u2014 a goose stole my shoe, flew it onto the roof, and only gave it back after I paid a ransom in breadcrumbs."


def validate_excuse(text: str) -> None:
    """Exit non-zero with a clear error unless the excuse is valid."""
    if not 1 <= len(text) <= 199:
        print(
            f"error: excuse must be 1-199 characters, got {len(text)}",
            file=sys.stderr,
        )
        raise SystemExit(1)
    if text.count(".") != 1 or not text.endswith("."):
        print(
            "error: excuse must be exactly one sentence "
            f"(one sentence-ending period, got {text.count('.')})",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    validate_excuse(EXCUSE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
