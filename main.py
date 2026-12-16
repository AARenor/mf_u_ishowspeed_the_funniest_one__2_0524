"""Write one short bed-excuse line for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "Your left foot found the cold end of the sheet, pulled back, and voted. The vote was one to one, so I broke the tie with the blanket."


def output_folder() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        name = os.environ.get("OUTPUT_DIR", "/output")
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
