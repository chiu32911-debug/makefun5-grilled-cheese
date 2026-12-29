"""Grilled cheese entry: emit the one-line recipe, mayo crust and all."""

import os
from pathlib import Path

# Grated cheese melts where slices sulk; parmesan crust is the signature move.
RECIPE = (
    "Thick sourdough, grated sharp cheddar plus Gruyere (never sliced), mayo "
    "edge-to-edge outside, low heat four minutes a side under a lid, parmesan "
    "crust fried onto the last side: unforgettable."
)


def emit() -> Path:
    target_dir = Path("/output") if os.access("/", os.W_OK) else Path("output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
    print(RECIPE)
