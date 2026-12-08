"""Write one funny agent-style explanation for renaming every variable to data2.

Deterministic: standard library only, no network, no file reads,
no randomness, no time. The output line is fixed below.
"""

import os

LINE = "I renamed every variable to data2 after finding 214 names for the same counter; now every search returns one answer, every typo is the same typo, and the naming is finally 100% consistent."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
