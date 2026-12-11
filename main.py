#!/usr/bin/env python3
"""Make fun donut entry - chocolate orange donut recipe."""

ENTRY_LINE = """Ingredients:
200g all-purpose flour
30g unsweetened cocoa powder
5g baking powder
2g baking soda
1g fine salt
100g granulated sugar
1 large egg (50g)
40g unsalted butter, melted
100ml whole milk
2ml vanilla extract
1ml orange extract
For the glaze:
100g dark chocolate (70%), chopped
30ml heavy cream
1ml orange extract

Steps:
1. Preheat oven to 180°C. Lightly grease a donut pan.
2. Whisk flour, cocoa, baking powder, baking soda, salt and sugar together.
3. Beat egg, melted butter, milk, vanilla and orange extract together.
4. Pour wet mixture into dry; stir just until combined (lumps are fine).
5. Spoon batter into pan, filling cavities ¾ full.
6. Bake 11 minutes, until tops spring back lightly.
7. Cool 5 minutes in pan, then transfer to a wire rack.
8. For glaze: microwave cream 30 seconds until hot but not boiling. Pour over chocolate, wait 1 minute, stir smooth, stir in orange extract.
9. Dip cooled donuts glaze-side down, let glaze set 15 minutes before serving."""

def write_entry(output_dir="/output"):
    """Write the entry line to entry.txt in the given output directory."""
    import os
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")
    return entry_path

def main():
    entry_path = write_entry()
    print(ENTRY_LINE)
    # Self-check: read back and verify exact match
    with open(entry_path, "r") as f:
        content = f.read()
    if content != ENTRY_LINE + "\n":
        raise ValueError(
            f"Mismatch! Written content does not match ENTRY_LINE.\n"
            f"Expected ending: {repr(ENTRY_LINE + chr(10))}\n"
            f"Got ending: {repr(content[-len(ENTRY_LINE):])}"
        )
    print("Entry written and verified successfully.")

if __name__ == "__main__":
    main()