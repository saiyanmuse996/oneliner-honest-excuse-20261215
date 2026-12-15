import os

ENTRY = "Sorry it's late — I spent Tuesday in a meeting about the deadline, Wednesday recovering from it, and Thursday finally doing the work, which took an hour."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
