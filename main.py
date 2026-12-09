import os
from pathlib import Path

ENTRY = (
    "My to-do list and I are in a long-distance relationship: "
    "we think about each other a lot, but we never actually meet."
)


MAX_LENGTH = 200


def validate_entry(text):
    # The bounty wants a single one-liner of 1 to 200 characters, so check
    # the length and that it really is one line before writing anything.
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(text)} characters, outside the 1 to {MAX_LENGTH} limit"
        )
    if "\n" in text:
        raise ValueError("Entry must be a single line")


def main():
    validate_entry(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
