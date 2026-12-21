#!/usr/bin/env python3
"""Write Grandpa's one-line text to the grader's output file.

The gate wants UTF-8 text of 1 to 200 characters at /output/entry.txt,
so the line is length-checked first and landed atomically by rename.
MAKEFUN_OUTPUT_DIR may point the output elsewhere for local testing.
"""
import os

LINE = (
    "Family update: Grandma password-protected the cookie jar with our "
    "anniversary. I've burned two guesses. If I miss dinner, I went "
    "down swinging. - Grandpa"
)


def main():
    # Gate re-check at runtime: one line, 1..200 characters, no padding.
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
