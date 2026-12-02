"""Name the Final Boss - make.fun entry (program/v1).

Writes a single original final-boss name to /output/entry.txt.
Deterministic: no time, no randomness, no network, no environment input.
The output file holds exactly the boss name, with no trailing newline,
so its character count is the name length (18, inside the 1-60 gate).
"""

import os

NAME = "THE SILENT VERDICT"

assert 1 <= len(NAME) <= 60, "boss name must fit the 1-60 character gate"
assert 1 <= len(NAME.split()) <= 3, "boss name must be one to three words"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
