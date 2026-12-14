# SPDX-License-Identifier: MIT
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough — make.fun entry.

Writes the entry picture (entry.png, shipped in this repo) to
/output/entry.png: a tiny flour-dusted kitchen robot, one glowing eye
squinting with pride, hoisting a lopsided, sagging sourdough loaf.
"""

import os


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(data) <= 1024 * 1024, len(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)
    print(f"wrote /output/entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
