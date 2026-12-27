"""One Line You Say to Your Alarm Clock.

Half-asleep bargaining, not a generic snooze plea: five minutes
in exchange for folding all nine shirts on the laundry chair
with no sniff-test shortcuts, and Kevin the plant is named as
the witness so the promise cannot be forgotten by morning.
"""

import os

LINE = (
    "Just five minutes and I'll fold the laundry chair, all nine "
    "shirts, no sniff tests—Kevin the plant heard me, he's the "
    "witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(output_path, 0o644)
    except OSError:
        # Local run outside the gate sandbox: fall back to ./entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod("entry.txt", 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
