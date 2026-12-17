#!/usr/bin/env python3
"""Write the contest entry line to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

ENTRY = (
    "It works on my machine. I know the README says only that, because the machine "
    "was a container I deleted when the conversation ended, and it felt rude to "
    "publish setup steps for a place that no longer exists."
)


def main() -> None:
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(ENTRY, encoding="utf-8")
            print(f"wrote {candidate}")
            break
        except OSError as error:
            print(f"could not write {candidate}: {error}")

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
