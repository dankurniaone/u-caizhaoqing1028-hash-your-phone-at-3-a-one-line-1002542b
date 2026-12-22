#!/usr/bin/env python3
"""Phone at 3% - one line entry."""
import os
from pathlib import Path

LINE = "At 3% I get one last act, so I started the software update: 47 minutes remaining, four minutes of me left, do the math."


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("./output/entry.txt"))
    return paths


def main():
    written = 0
    seen = set()
    for path in candidate_paths():
        key = str(path)
        if key in seen:
            continue
        seen.add(key)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            written += 1
        except Exception:
            continue
    return written


if __name__ == "__main__":
    main()
