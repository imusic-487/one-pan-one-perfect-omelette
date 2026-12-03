#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes the entry text to /output/entry.txt (the kit's output path).
Python 3.13 standard library only; no network, no input files.
"""

import os

ENTRY = """THE GOLDEN 3-EGG OMELETTE

You need: 3 large eggs, 1 tbsp butter, 2 tbsp grated Gruyère, 1 tbsp chives, 1 tbsp milk, 1/4 tsp salt, a pinch of pepper.

1. Whisk eggs, milk, salt and pepper for 30 seconds until just frothy.
2. Melt butter in an 8-inch nonstick pan over medium heat, 1 minute, until foamy and nutty.
3. Pour in eggs. Stir gently for 20 seconds, then leave to set for 30 seconds.
4. While the top is still wet, scatter cheese and chives on one half. Cook 20 seconds more.
5. Fold in half, slide onto a warm plate, rest 30 seconds. The centre stays soft and custardy.

VARIATIONS
(1) Kimchi & cheddar: swap chives for 2 tbsp chopped kimchi — spicy, tangy, melty.
(2) Mushroom & thyme: sauté 3 sliced mushrooms in the butter 2 minutes before adding eggs.

TIPS
(1) Medium heat, never high: high heat is what turns eggs rubbery.
(2) Take the pan off the heat while the top still looks wet; it finishes on the plate.
(3) Serve at once — an omelette waits for no one.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
