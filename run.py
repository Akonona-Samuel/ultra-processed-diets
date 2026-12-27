"""Execute the repository's plain Python notebook cells in separate processes."""
import os
from pathlib import Path
import subprocess
import sys

import nbformat

ROOT = Path(__file__).resolve().parent
BOOKS = sorted((ROOT / "notebooks").glob("[0-9][0-9]_*.ipynb"))


def main():
    if len(BOOKS) != 4:
        raise RuntimeError("Expected four analysis notebooks.")
    for path in BOOKS:
        print(path.stem, flush=True)
        book = nbformat.read(path, as_version=4)
        nbformat.validate(book)
        cells = [cell.source for cell in book.cells if cell.cell_type == "code"]
        subprocess.run(
            [sys.executable, "-X", "utf8", "-"],
            input="\n\n".join(cells).encode("utf-8"),
            cwd=ROOT,
            env={**os.environ, "MPLBACKEND": "Agg"},
            check=True,
        )


if __name__ == "__main__":
    main()
