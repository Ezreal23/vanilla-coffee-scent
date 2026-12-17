import os

TEXT = """Velvet Espresso Vanilla (1 room, 2 hours)
Use: 750 ml water; 25 g medium-roast coffee beans, lightly cracked; 1 vanilla pod (3 g), split/scraped; 8 g brown sugar; 2 g cocoa; 1 cracked cardamom pod; 3 g dried orange peel; 1/2 cinnamon stick (1 g).
1. Dry-toast coffee, cardamom, cinnamon in a 1-litre pan on low, 60 seconds, shaking; fragrant, not smoking.
2. Add water, vanilla pod/seeds, sugar, cocoa, peel; stir once.
3. Heat to 85C; bare simmer uncovered 90-120 min, adding 100 ml hot water every 30 min; never boil dry.
Cracked beans avoid bitterness; tiny accents keep vanilla/coffee equal.
Scent: round espresso in creamy vanilla, cocoa-orange/spice as a whisper - a quiet hotel lounge after dessert.
Room scent only: never on skin or to drink. Discard after use.
"""


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
