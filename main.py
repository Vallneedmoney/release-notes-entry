#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog entry.

Writes the final line to /output/entry.txt (UTF-8, no trailing newline).
Stdlib only. Deterministic: same bytes on every run.
"""
import os

LINE = (
    # Closing lands last: the whispered "please" is the joke's punch.
    "v1.0.9 \u2014 Router rebooted 14 times this week. Known issue: "
    "user still unplugs it, counts to ten, and whispers 'please' "
    "before plugging it back in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
