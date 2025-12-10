import glob
import json
import os
from pathlib import Path

INPUT_DIR = Path("./recipe_mystical")
OUTPUT_DIR = Path("./src/main/resources/data/mmreprocessing/recipe")

os.makedirs(OUTPUT_DIR, exist_ok=True)


def convert_recipe(data):
    conditions = data.get("neoforge:conditions", [])

    input_item = data["input"]["item"]

    output_item = data["result"]["id"]
    output_count = data["result"].get("count", 1)

    new_recipe = {
        "type": "mekanism:enriching",
        "input": {"count": 1, "item": input_item},
        "output": {"count": output_count, "id": output_item},
    }

    if conditions:
        new_recipe["neoforge:conditions"] = conditions

    return new_recipe


files = glob.glob(os.path.join(INPUT_DIR, "*.json"))
print(f"Found {len(files)} recipes. Converting...")

for filepath in files:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        if data.get("type") != "mysticalagriculture:reprocessor":
            print(f"Skipping {os.path.basename(filepath)}: Not a reprocessor recipe")
            continue

        new_data = convert_recipe(data)

        out_path = OUTPUT_DIR / os.path.basename(filepath)

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(new_data, f, indent=2)

    except Exception as e:
        print(f"Error converting {filepath}: {e}")

print(f"Done! Check the {OUTPUT_DIR}.")
