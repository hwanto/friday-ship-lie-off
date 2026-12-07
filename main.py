"""Friday Ship Lie-Off entry writer.

Writes the chosen one-liner to /output/entry.txt exactly as selected,
with no trailing newline added.
"""

import os

SHIP_FIB = "It's just a small config change, what could go wrong?"


def _target_folder():
    override = os.environ.get("OUTPUT_DIR")
    return override if override else "/output"


def _drop_line(folder, line):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def main():
    _drop_line(_target_folder(), SHIP_FIB)


if __name__ == "__main__":
    main()
