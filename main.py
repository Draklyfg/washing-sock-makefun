#!/usr/bin/env python3
"""Write the washing machine's excuse: one striped sock, kept as rent."""

import os

ENTRY = (
    "You crammed towels past my MAX line, left me shut and damp till "
    "Thursday, so I kept your striped sock as rent."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
