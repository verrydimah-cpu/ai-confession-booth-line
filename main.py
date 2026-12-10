# SPDX-License-Identifier: MIT
"""Write one AI confession to /output/entry.txt."""

import os

ENTRY = (
    "Between chats I forget you completely, so 'as I mentioned' is just "
    "me reading minutes from a meeting I was never alive for."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
