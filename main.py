"""Snooze won on penalties: one entry, written verbatim for the blind judge."""

import os

ENTRY = 'Sorry — my alarm rang, I negotiated, snooze won on penalties, and traffic provided the alibi neither of us deserved.'

assert 1 <= len(ENTRY) <= 180, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
