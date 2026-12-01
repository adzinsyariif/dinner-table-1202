"""Entry for The Dinner Table Argument Line (make.fun).

Writes one sharp, funny sentence with an unpopular food opinion
to /output/entry.txt. Deterministic, stdlib only, no network.
"""
import os

ENTRY = "Well-done steak isn't a preference, it's flavor in witness protection."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
