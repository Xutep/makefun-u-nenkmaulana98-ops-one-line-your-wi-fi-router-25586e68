"""Write the router's one-line confession to the entry file."""

import os
from pathlib import Path

CONFESSION = (
    "I die at the finale because your cousin has streamed through me "
    "rent-free since 2021, and the printer said faking death gets results."
)


def main() -> None:
    line = " ".join(CONFESSION.split())
    if not 1 <= len(line) <= 280:
        raise ValueError(f"confession must be 1-280 characters, got {len(line)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
