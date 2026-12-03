from pathlib import Path


RECIPE = """Brown-Butter Gruyère Omelette
Ingredients: 3 large eggs; 1 tsp cold water; 1/8 tsp salt; 1 tbsp butter; 30 g Gruyère; 1 tbsp chives; 1/16 tsp pepper; 1 tsp crème fraîche.
1. Beat eggs, water, salt and pepper 20 seconds, just to blend.
2. Heat a 20 cm nonstick pan on medium 1 minute. Swirl butter 45 seconds until foamy, nut-brown.
3. Pour in eggs. For 60 seconds, pull set edges inward every 10 seconds and tilt pan to fill gaps. Lower to medium-low if browning fast.
4. When glossy and trembling, add cheese and chives to one half; wait 15 seconds. Fold, slide onto warm plate, rest 30 seconds; top with crème fraîche.
Variations: Smoky: replace cheese with 25 g sautéed mushrooms + 20 g smoked Gouda; add 1/4 tsp thyme. Kimchi: use 25 g cheddar + 1 tbsp drained chopped kimchi + 1/16 tsp chili flakes.
Three tips: 1) Cold water steams for lift. 2) Stop beating when blended; foam dries eggs. 3) Remove from heat while center trembles; carryover heat keeps it fluffy, golden, never rubbery."""


Path("/output/entry.txt").parent.mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(RECIPE, encoding="utf-8")
