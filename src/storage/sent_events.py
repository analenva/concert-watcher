import json
from pathlib import Path

SENT_EVENTS_FILE = Path(__file__).resolve().parents[2] / "data" / "sent_events.json"


def load_sent_ids():
    if not SENT_EVENTS_FILE.exists():
        return set()

    with SENT_EVENTS_FILE.open(encoding="utf-8") as file:
        return set(json.load(file))


def save_sent_ids(sent_ids):
    SENT_EVENTS_FILE.parent.mkdir(exist_ok=True)
    with SENT_EVENTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(sorted(sent_ids), file, indent=4)
        file.write("\n")
