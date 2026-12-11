"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line to /output/entry.txt.
Standard library only.

Three ingredients only: baby potatoes, Parmesan, and lemon.
The trick is patience: smash the boiled potatoes flat onto the
grated Parmesan and leave them untouched so the cheese can set
into a lacy golden crust before one flip and a lemon finish.
"""

import os

# The recipe, built in cooking order so each step stays visible.
# Revision: dropped "till tender" and the bare flip; the saved
# characters buy "flip once" (cookable timing) and the payoff
# "bistro-crisp", which sells the tastes-expensive brief.
BOIL = "Boil baby potatoes"
SMASH = "smash flat onto grated Parmesan"
TRICK = "leave untouched till a lacy golden crust forms"
FINISH = "flip once, finish with lemon zest and juice: bistro-crisp"

ENTRY = f"{BOIL}, {SMASH}, {TRICK}, {FINISH}."


def validate(text: str) -> str:
    """One line, 1-160 chars, naming exactly the three ingredients."""
    text = " ".join(text.split())
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} out of range 1-160")
    if "\n" in text:
        raise ValueError("entry must be one line")
    for ingredient in ("baby potatoes", "Parmesan", "lemon"):
        if ingredient not in text:
            raise ValueError(f"missing ingredient: {ingredient}")
    # Guard the 3-ingredient promise: no fourth ingredient may sneak
    # in by name, and the one small trick must stay explicit.
    lowered = text.lower()
    words = {word.strip(",:.") for word in lowered.split()}
    for extra in ("oil", "butter", "salt", "pepper", "garlic", "cream"):
        if extra in words:
            raise ValueError(f"fourth ingredient named: {extra}")
    if "leave untouched" not in lowered or "lacy golden crust" not in lowered:
        raise ValueError("the one small trick is missing")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
