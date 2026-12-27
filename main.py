"""A 3 PM text message from an empty desk mug."""

import os

ENTRY = (
    "3:00 pm check-in from your mug: empty since noon, you're typing "
    "in all caps, and we both know a refill fixes at least one of us. "
    "no pressure."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
