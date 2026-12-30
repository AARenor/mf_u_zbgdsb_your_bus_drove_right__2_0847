import os
import sys
from pathlib import Path

TEXT = "I stopped for you in my head, and you missed it because my head has no doors."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
