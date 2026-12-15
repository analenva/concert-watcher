import json
from pathlib import Path

FAVORITES_FILE = Path(__file__).with_name("favorites.json")


def load_favorites():
    with FAVORITES_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def save_favorites(bands):
    with FAVORITES_FILE.open("w", encoding="utf-8") as file:
        json.dump(bands, file, indent=4, ensure_ascii=False)
        file.write("\n")
