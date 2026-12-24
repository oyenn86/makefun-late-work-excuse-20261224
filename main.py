"""Write one original one-line excuse for being late to work."""

import os

EXCUSE = (
    "Sorry I'm late: my alarm hit snooze, my bus hit traffic, "
    "and somehow I'm the only one getting a performance review."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
