"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes one line (<=160 chars) to /output/entry.txt.
Reincheck = rain check: the plan you keep for when the first plan fails,
which is exactly a backup reindeer's job. The spare nose in a lunchbox,
still warm, is the surprise image that makes the name stick.
"""
import os

LINE = (
    "Meet Reincheck, Santa's backup reindeer: "
    "Rudolph's spare nose rides in his lunchbox, still warm."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
