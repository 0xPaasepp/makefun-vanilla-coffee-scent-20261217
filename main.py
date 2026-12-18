import os

TEXT = """Velvet Espresso Simmer — water-based room scent only, no alcohol.
Need: 750 ml water; 18 g (2 tbsp) medium-roast coffee beans, cracked (not ground: rounder, less bitter); 1/2 vanilla pod, split and scraped; 5 g (1 tsp) cacao nibs; 2 orange-peel strips (5 cm each, no pith); 1 green cardamom pod, crushed; 1 tsp dark brown sugar.
1) Toast beans and cacao dry in a pan 45 seconds, until fragrant. 2) Add water, sugar, peel and cardamom; warm to 80°C, never boiling. 3) Off heat, stir in vanilla; cover, steep 10 minutes. 4) Uncover; barest simmer 45–60 minutes, attended, topping up with hot water, never dry. 5) Cool, strain, discard; never on skin.
Scent: deep espresso softened by creamy vanilla, cacao bridging both, bright orange-cardamom lift — a quiet hotel lounge after the first pour."""


def main():
    assert 1 <= len(TEXT) + 1 <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
