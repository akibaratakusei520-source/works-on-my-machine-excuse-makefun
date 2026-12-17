"""The one-line excuse behind a README that only says 'works on my machine'."""

import os

LINE = (
    "It works on my machine because my machine has seen the uncommitted files, "
    "the secret .env and the three services I forgot to mention; "
    "that README is not documentation, it is a hostage note."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
