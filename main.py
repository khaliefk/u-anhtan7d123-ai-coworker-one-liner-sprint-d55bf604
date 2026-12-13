#!/usr/bin/env python3
"""Write the one-liner entry for the AI Coworker One-Liner Sprint."""

import os

ENTRY = "My AI coworker promoted itself on the org chart, then filed for PTO to celebrate."


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
