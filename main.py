#!/usr/bin/env python3
"""Write the one line spoken to an alarm clock when it rings and you do not
want to get up. Gate: UTF-8, one line, 1-160 characters, not only whitespace.
"""
import os

LINE = (
    "Okay, okay \u2014 I will get up in nine minutes. Tomorrow-you, "
    "I am billing you for this one."
)

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

if __name__ == "__main__":
    main()
