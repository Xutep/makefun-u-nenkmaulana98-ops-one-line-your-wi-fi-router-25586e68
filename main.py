"""Write the router's one-line confession to the entry file."""

import os
from pathlib import Path

CONFESSION = (
    "I die at the finale because your cousin has streamed through me "
    "rent-free since 2021, and the printer said faking death gets results."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
