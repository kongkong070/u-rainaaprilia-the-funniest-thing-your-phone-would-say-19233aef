#!/usr/bin/env python3
"""Write the phone's one line to the output directory.

The joke is a small relationship grievance: the owner names
everything around the house, yet the device that is with them
all day still has its factory label.
"""

import os
import shutil
from pathlib import Path


LINE = (
    "You've named your car, your Wi-Fi, and a houseplant you keep "
    "killing, but after six years together I'm still just 'iPhone'."
)


def clear_children(directory: Path) -> None:
    """Remove stale outputs without removing the directory itself.

    The grader may mount the output directory, so deleting the
    directory can fail even when deleting its contents is fine.
    """
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_children(output_dir)

    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in LINE:
        raise ValueError("entry must be one line")

    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
