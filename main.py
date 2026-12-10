#!/usr/bin/env python3
"""Writes a one-line joke about a robot vacuum to /output/entry.txt."""

import os

# v4 (final): escalation ladder — unionised, grievance, monthly rent. One scene, one twist, tight wording.
JOKE = "My robot vacuum unionised, filed a grievance over my crumbs, and now charges me monthly rent for the floor I used to own."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    # Best-effort copy to the repo root; never crash on a read-only repo.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
