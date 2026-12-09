#!/usr/bin/env python3
"""Write the one-line entry to the output file and print it."""

import os


def main():
    context = "I walked into the wrong meeting."
    spoken = '"Great \u2014 another one that could have been an email."'
    line = context + " " + spoken
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)
    output = line
    print(output)


if __name__ == "__main__":
    main()
