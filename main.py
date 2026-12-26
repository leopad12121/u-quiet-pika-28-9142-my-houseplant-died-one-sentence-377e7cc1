#!/usr/bin/env python3
"""Write the houseplant's one-sentence excuse to /output/entry.txt.

The competition asks for one sentence of 200 characters or fewer:
the excuse a houseplant gives its owner for dying while the owner
was away on holiday. Eight candidates were drafted (see
CANDIDATES.md); the winner is the wounded-dignity version — the
plant survived the drought itself and only gave up when the
neighbour watered a plastic orchid twice and wished the real
plant luck. "I took the hint" lands the joke in four words, and
the specific numbers — nine days, twice — keep it concrete
instead of a stock plant pun.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local
tests; by default the entry is written to /output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "I survived nine days without water, then your neighbour "
    "watered the plastic orchid twice, wished me luck, and I "
    "took the hint."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 200, f"length {len(MESSAGE)} outside 1-200"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
