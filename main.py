"""Cat Night Shift entry: one image of a cat working a night shift.

Copies the bundled ``entry.jpg`` byte-for-byte to ``entry.png`` under
``$OUTPUT_DIR`` (default ``/output``); the image itself is the entry,
so this program must not re-encode or alter it.
"""

import os
import shutil
from pathlib import Path


def main():
    # OUTPUT_DIR lets local runs redirect output; judging uses /output.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Resolve next to this file so the copy works from any cwd.
    source_image = Path(__file__).resolve().parent / "entry.jpg"
    assert source_image.exists(), 'entry.jpg missing'
    shutil.copyfile(source_image, output_dir / "entry.png")


if __name__ == "__main__":
    main()
