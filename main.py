#!/usr/bin/env python3
"""One Command, Every Day - make.fun entry.

Writes a single line naming the one terminal command reached for
every day, to /output/entry.txt. Deterministic, no network, no input.
"""

ENTRY = (
    "Before every commit I run `git add -p` to stage hunk by hunk, "
    "so stray debug lines never slip in and I never waste time "
    "amending the commit afterwards."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
