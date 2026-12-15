"""Hand in the formula guide.

Byte-copies the committed entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./out) and makes it world-readable for the grader,
which reads /output as a different user. Pure standard library.
"""
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ROOT / "out"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    shutil.copyfile(ROOT / "entry.txt", target)
    os.chmod(target, 0o644)
    print(f"entry.txt handed in ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
