"""Entry for make.fun bounty: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes the one-line recipe to /output/entry.txt.
"""
import os

ENTRY = (
    "Potatoes, cream, garlic: 2mm slices layered raw, baked 150C 90 minutes, "
    "rested 10 so the layers stand — dauphinoise from a Lyon bistro."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the gate is one line of 1-160 UTF-8 characters.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 160, f"entry is {len(written)} chars, gate is 1-160"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
