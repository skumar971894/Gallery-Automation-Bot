
import json
import os
from pathlib import Path

# Private state file.
# We will connect this path to private storage later.
STATE_FILE = Path(
    os.environ.get("GALLERY_STATE_FILE", "private_data/data.json")
)


def empty_state():
    return {
        "queues": {},
        "seen": []
    }


def load_state():
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not STATE_FILE.exists():
        return empty_state()

    try:
        with STATE_FILE.open("r", encoding="utf-8") as file:
            state = json.load(file)

        if not isinstance(state, dict):
            raise ValueError("Invalid storage format")

        state.setdefault("queues", {})
        state.setdefault("seen", [])

        return state

    except (json.JSONDecodeError, ValueError) as error:
        raise RuntimeError(
            "Storage data is invalid. Original data was preserved."
        ) from error


def save_state(state):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = STATE_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(state, file, indent=4)

    temporary_file.replace(STATE_FILE)


def item_key(item):
    return str(item.get("id") or item.get("url") or "")


def is_seen(item):
    key = item_key(item)

    if not key:
        return False

    state = load_state()
    return key in state["seen"]


def add_to_queue(category, items):
    state = load_state()

    queue = state["queues"].setdefault(category, [])
    existing = {
        item_key(item)
        for item in queue
        if item_key(item)
    }

    added = 0

    for item in items:
        key = item_key(item)

        if not key:
            continue

        if key in existing or key in state["seen"]:
            continue

        queue.append(item)
        existing.add(key)
        added += 1

    save_state(state)
    return added


def get_queue(category):
    state = load_state()
    return state["queues"].get(category, [])


def remove_from_queue(category, item):
    state = load_state()
    queue = state["queues"].get(category, [])

    key = item_key(item)

    state["queues"][category] = [
        queued_item
        for queued_item in queue
        if item_key(queued_item) != key
    ]

    save_state(state)


def mark_seen(item):
    key = item_key(item)

    if not key:
        return

    state = load_state()

    if key not in state["seen"]:
        state["seen"].append(key)

    save_state(state)


def queue_count(category):
    return len(get_queue(category))
