"""Write one original one-line excuse for being late to work."""

import os

EXCUSE = (
    "Sorry I'm late: my alarm hit snooze, traffic went on strike, "
    "and somehow I'm the only one on a performance improvement plan."
)


def validate(excuse: str) -> None:
    """Enforce the bounty gate: one non-blank line of 1-140 characters."""
    if not excuse.strip():
        raise ValueError("excuse must not be blank or whitespace only")
    if excuse != excuse.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(excuse) <= 140:
        raise ValueError(f"excuse is {len(excuse)} characters; limit is 140")


def main() -> None:
    validate(EXCUSE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
