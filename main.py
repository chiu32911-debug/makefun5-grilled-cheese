"""One-Line Recipe for the Perfect Grilled Cheese Sandwich: write the one line (191 chars) to /output/entry.txt."""

import os

LINE = 'Thick sourdough, grated sharp cheddar plus Gruyere (never sliced), mayo edge-to-edge outside, low heat four minutes a side under a lid, parmesan crust fried onto the last side: unforgettable.'


def main() -> None:
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
