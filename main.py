"""Funniest one-line excuse for hitting snooze.

Writes one English sentence to /output/entry.txt (falling back to
./entry.txt locally), within the 1-200 character gate.
Candidates considered: a dream about not sleeping demanding a
refund; yesterday-me setting the alarm like he pays rent while
today-me files an appeal; dreaming the whole day already and
claiming overtime; a dream butler who knew better than to ring.
"""
import os

LINE = (
    "Five more minutes, please — yesterday-me set you for six "
    "like he pays the rent, so today-me is filing a formal appeal."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
