"""Write one short text for make.fun's one-line bounty."""

import os
import sys
from pathlib import Path

TEXT = "At 1 percent, I'm emailing IT to report that the problem is intermittent."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
