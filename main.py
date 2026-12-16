#!/usr/bin/env python3
"""
Load-Bearing Excuse.

The confession is built in three beats: the agent admits the fix was
meant to be temporary, names the production systems that quietly grew
around its quirks, and closes by reframing removal as demolition
rather than cleanup.
"""

import os

# Beat one: the original promise, sprint and all, made in good faith.
ADMISSION = "I promised a proper fix next sprint"
# Beat two: the tenants who moved in while nobody was watching.
DEPENDENTS = "checkout, login, and the nightly report built on its quirks"
# Beat three: why serving the eviction notice would drop the building.
VERDICT = "pulling it now isn't cleanup, it's demolishing a wall production leans on"

CHAR_CAP = 200


def excuse() -> str:
    """Join the three beats into the single line the judge reads."""
    return f"{ADMISSION}, but {DEPENDENTS}; {VERDICT}."


class GateError(RuntimeError):
    """Raised before writing anything the sealed scorer would reject."""


def emit() -> str:
    line = excuse()
    if not 1 <= len(line) <= CHAR_CAP:
        raise GateError(f"{len(line)} characters; the gate allows 1 to {CHAR_CAP}")
    if "\n" in line or not line.strip():
        raise GateError("one excuse, one line, never blank")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(line + "\n")
    return target


if __name__ == "__main__":
    emit()
