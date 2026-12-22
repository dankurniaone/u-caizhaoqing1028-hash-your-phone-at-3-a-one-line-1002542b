import os

LINE = (
    "Final update: your meeting moved up to 6:30, your alarm was set for 6, "
    "and I'm dying at 3%, so good luck waking up."
)


def checked_line():
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one non-empty line")
    if len(line) >= 140:
        raise SystemExit(f"entry is {len(line)} characters, limit is under 140")
    return line


def main():
    line = checked_line()
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))

    written = 0
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line)
            written += 1
        except OSError:
            pass
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
