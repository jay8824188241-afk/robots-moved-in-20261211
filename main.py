#!/usr/bin/env python3
"""A tiny household audit that emits one joke about domestic robots.

The appliances are assembled as scenes, checked against the contest gate,
then written exactly once with no trailing decoration.
"""

import sys
from pathlib import Path

# Three small humiliations, escalating from climate to housekeeping to caffeine.
SCENES = (
    "I apologized to my thermostat for touching it",
    "my vacuum left a performance review of my crumbs",
    "my kettle said, 'We talked about this,' before my second coffee",
)


def build_entry() -> str:
    opening = "I knew the robots had taken over when"
    return f"{opening} {SCENES[0]}, {SCENES[1]}, and {SCENES[2]}."


def audit(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry length {len(text)} is outside 1..240")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    entry = build_entry()
    audit(entry)
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so repeat runs are byte-identical everywhere.
    with open(destination, "wb") as handle:
        handle.write(entry.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
