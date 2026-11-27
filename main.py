# Write the printer's comeback for the make.fun scorer.
import os
from pathlib import Path


TEXT = "I logged your first thump as feedback and the next two as copies."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))


if __name__ == "__main__":
    main()
