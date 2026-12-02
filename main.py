#!/usr/bin/env python3
"""Entry for the make.fun bounty "Pitch the 1 kg High-Protein Pizza".

Writes the pitch text to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
The pitch: a 1 kg pizza whose dough (bread flour + Greek yogurt), mozzarella,
parmesan and chicken breast carry it to 139 g of protein, sold as real
Friday-night food rather than a compromise.
"""
import os

TEXT = "One kilo of pizza, 139 g of protein, and not a scoop of protein powder in sight. The dough does the heavy lifting: 250 g bread flour kneaded with 125 g Greek yogurt, 75 g water, yeast and salt — soft and tangy. Spoon over 135 g of garlic passata, then 185 g of low-moisture mozzarella for the pull and 45 g of parmesan for the salty edge. Top it with 165 g of sliced chicken breast and 15 g of red onion and basil, and bake it in a 250 °C home oven until the crust blisters. Crisp edges, molten middle, Friday-night eating — the kilo just happens to out-protein your shake."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate (per kit): /output/entry.txt must be UTF-8 text of 1 to 600
    # characters, not only white space.
    assert 1 <= len(TEXT) <= 600, "gate: entry must be 1-600 characters"
    assert TEXT.strip(), "gate: entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
