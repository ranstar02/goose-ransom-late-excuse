"""Goose Ransom — Funniest Late Excuse (make.fun entry).

Writes one sentence — an excuse for arriving late to a meeting —
to the output path from ENTRY_OUTPUT (default /output/entry.txt).
Stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

EXCUSE = "Sorry I'm late \u2014 a goose stole my shoe, flew it onto the roof, and only gave it back after I paid a ransom in breadcrumbs."


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
