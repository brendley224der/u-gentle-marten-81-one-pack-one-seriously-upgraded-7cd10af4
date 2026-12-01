"""Miso-butter ramen: one pack of instant noodles, seriously upgraded.

Pure-stdlib program. Writes the complete recipe to /output/entry.txt and
validates it against the gate: UTF-8 text of 1 to 1000 characters.
"""

import os

RECIPE = """MISO-BUTTER RAMEN

BROTH BOOST: 1 tsp white miso, 1 tsp soy sauce, 1 tsp toasted sesame oil, 1 tsp smooth peanut butter, 1/2 tsp chilli crisp, juice of 1/2 lime.
PROTEIN: 2 rashers streaky bacon, sliced into ribbons.
VEG: 1 spring onion, sliced; a handful of spinach.
EGG: 1 large egg.
TOPPINGS: 1 tsp sesame seeds; chilli crisp to taste.

METHOD: Boil 400 ml water on high. Add noodles and sachet; cook 2 min. Stir in the broth boost; simmer 30 sec till glossy. Add bacon; simmer on medium 1 min. Add spinach; wilt 20 sec. Crack in the egg, cover, cook on low 2 min for a jammy yolk. Pour into a warm bowl, noodles first; top with spring onion, sesame and chilli crisp. Eat within 5 min.

VARIATIONS: Veggie — 60 g mushrooms for the bacon, plus 1 tsp rice vinegar. Kimchi — kimchi brine for the lime; top with kimchi.
TIPS: Cook noodles 30 sec short of packet time. Warm the bowl first. Add spinach and egg last so nothing goes soggy.
"""


def main():
    text = RECIPE
    encoded = text.encode("utf-8")
    chars = len(text)
    if not (1 <= chars <= 1000):
        raise SystemExit(f"recipe is {chars} characters, gate needs 1-1000")
    if not text.strip():
        raise SystemExit("recipe is blank")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {path}: {chars} characters, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
