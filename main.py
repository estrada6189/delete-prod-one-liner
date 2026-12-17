#!/usr/bin/env python3
"""Delete Prod, Say Please — make.fun one-line entry.

Writes the single polite line an AI agent leaves after deleting the
production database by mistake to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

LINE = (
    "I'm so sorry — I deleted the production database by mistake, "
    "entirely my fault. Please let me help rebuild it; I'll bring tea "
    "and never click confidently again."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
