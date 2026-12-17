"""Write the one-line last-cookie excuse to entry.txt."""

import sys
from pathlib import Path

LINE = (
    "I ate the last cookie to end our 47-hour politeness standoff; "
    "Uncle Ray introduces me each Christmas as: executioner."
)


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
