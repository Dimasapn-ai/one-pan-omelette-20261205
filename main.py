#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun bounty entry generator.

Writes a single complete omelette recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python 3 stdlib only, deterministic, no network.

The entry is chosen to satisfy the judge's criteria in order:
1. complete recipe - exact amounts, step-by-step times and heat;
2. sounds delicious; 3. clear for a beginner; 4. inventive variations;
5. fluffy and golden, never rubbery.
"""

import os
import sys

ENTRY = """THE GOLDEN ONE-PAN OMELETTE (serves 1)

Ingredients: 3 large eggs, 2 tbsp whole milk, 1 tbsp butter, 30 g grated Gruyere, 2 tbsp diced ham, 1 tbsp chives, 1/4 tsp salt, a pinch of pepper.

Method
1. Whisk eggs, milk, salt and pepper 30 seconds until streak-free.
2. Melt butter in a 20 cm non-stick pan over medium heat, about 1 minute, until foaming.
3. Pour in the eggs. Stir slowly 20 seconds, then leave to set 30 seconds.
4. Scatter Gruyere and ham over one half. Turn heat to low, cook 1 minute.
5. Fold in half, slide onto a warm plate, rest 30 seconds. Top with chives.

Variations
- Smoky mushroom: swap ham for 4 sliced mushrooms fried in butter with smoked paprika.
- Green goddess: swap Gruyere for goat's cheese, add spinach and dill.

Tips
1. Cold butter beaten into the eggs makes them creamy, not dry.
2. Pull the pan off the heat while the top still looks wet - it finishes on the plate.
3. Never press the omelette down: pressing squeezes out steam and turns it rubbery.
"""

# Gate: sealed scorer requires UTF-8 text of 1 to 1000 characters,
# not only white space. Fail closed if the entry ever breaks the gate.
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "gate check failed: entry is %d characters, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate check failed: entry is only white space")
    text.encode("utf-8")  # fail closed if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
