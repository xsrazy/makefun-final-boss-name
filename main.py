"""Write the final boss name to /output/entry.txt.

The entry is a single original final boss name: three words, no trailing
newline, inside the 1 to 60 character gate. Python 3 stdlib only.
"""

import os
import stat

BOSS_NAME = "The Last Verdict"


def validate(name: str) -> None:
    if not isinstance(name, str):
        raise ValueError("entry must be a string")
    if not name.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(name) <= 60:
        raise ValueError("entry must be 1 to 60 characters")
    words = name.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("entry must be 1 to 3 words")


def main() -> None:
    validate(BOSS_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
