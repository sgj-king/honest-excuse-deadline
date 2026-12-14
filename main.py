"""Honest excuse entry: one self-aware line about missing a deadline.

The line admits the deadline was remembered daily and that organized
panicking replaced the actual work, rather than blaming outside events.
"""

import os
from pathlib import Path

LINE = "I didn't forget the deadline; I remembered it every day and panicked so efficiently that panicking became the whole project."

assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
