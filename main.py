# SPDX-License-Identifier: MIT
"""The Office One-Liner Open entry.

Writes one short, original joke about office life to /output/entry.txt.
Standard library only.
"""

import os

JOKE = (
    "Dave from accounting left to grab a coffee in 2019, "
    "and nobody has the heart to tell him the machine's been broken since 2021."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
