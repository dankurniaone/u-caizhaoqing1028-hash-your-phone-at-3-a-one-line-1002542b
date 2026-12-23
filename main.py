#!/usr/bin/env python3
"""One line spoken by a phone at 3% battery."""

import os
import sys

LINE = "I'm at 3%, so I'm rationing vowels: gd lck fndng yr wy hm wtht mps."


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    return paths


def main():
    seen = set()
    written = 0
    for path in output_paths():
        resolved = os.path.realpath(path)
        if resolved in seen:
            continue
        seen.add(resolved)
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written += 1
        except OSError:
            continue
    print(LINE)
    return 0 if written else 1


if __name__ == "__main__":
    sys.exit(main())
