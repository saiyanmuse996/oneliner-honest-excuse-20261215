"""The Honest Excuse: one line for the boss, too honest to be safe."""

import os

ENTRY = (
    "Sorry it's late — I spent Tuesday in a meeting about the deadline, "
    "Wednesday recovering from it, and Thursday finally doing the work, "
    "which took an hour."
)
LIMIT = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is {LIMIT}")
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char excuse to {target}")


if __name__ == "__main__":
    main()
