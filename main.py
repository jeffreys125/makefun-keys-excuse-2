"""Keys Locked Themselves Inside - a make.fun entry.

The keys stayed home on purpose: guarding the fruit bowl was the
more important job this morning. Some errands can wait; the fruit
bowl, apparently, cannot be left unguarded.
"""

import os
from pathlib import Path

WINNING_LINE = (
    "We took one look at your 'quick five-minute errand' face and "
    "decided the fruit bowl needed guarding more than you needed us."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    line = WINNING_LINE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.count(".") == 1, "entry must be a single sentence"
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
