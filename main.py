"""Write the entry text to the make.fun output location."""

import os
from pathlib import Path

ENTRY = "Boss, up at 7, showered, sat to put socks on. Woke at 11, one sock on. The other sock and I are coming."


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not configured:
        return Path("/output/entry.txt")
    path = Path(configured)
    if configured.endswith(".txt"):
        return path
    return path / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
