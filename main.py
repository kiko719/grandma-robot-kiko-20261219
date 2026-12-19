"""Explain your job to Grandma in one sentence (make.fun one-liner).

The joke compresses prompt engineering into kitchen-table terms: the
"very confident robot" is the model, asking politely is prompting, and
charging people when it guesses right is the business model. It stays
warm and plain-spoken, the way you would actually talk to Grandma.
"""

import os
from pathlib import Path

LINE = (
    "I teach a very confident robot by asking it the same question "
    "politely, then charge people when it finally guesses right, Grandma."
)


def validate(line: str) -> int:
    """Return the word count, enforcing the bounty's shape rules."""
    words = line.split()
    assert 0 < len(words) <= 25, "line must be 1-25 words"
    assert "\n" not in line, "line must be a single line"
    assert line.endswith("."), "line must end as a sentence"
    assert sum(line.count(mark) for mark in ".!?") == 1, "one sentence only"
    return len(words)


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write raw bytes so the entry is byte-identical on every run/platform.
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
