#!/usr/bin/env python3
"""One-liner entry: Your Fridge Light Saw Everything at 3 A.M."""

import os
from pathlib import Path

LINE = (
    "3 a.m., Ana's tiramisu, cocoa crater smoothed flat with a spoon, "
    "'just the top.' She leveled the evidence; blame Marco at breakfast."
)


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
