
from scraper import collect_all
from storage import load_data, save_data
from config import SUBCATEGORIES


def update_queues(data, collected):
    seen = set(data["seen"])
    total_added = 0

    for category, image_urls in collected.items():

        if category not in data["queues"]:
            data["queues"][category] = []

        queue = data["queues"][category]

        settings = SUBCATEGORIES.get(category, {})
        target_stock = settings.get("target_stock", 100)

        added = 0

        for image_url in image_urls:

            if len(queue) >= target_stock:
                break

            if image_url in seen:
                continue

            if image_url in queue:
                continue

            queue.append(image_url)
            seen.add(image_url)

            added += 1
            total_added += 1

        print(f"{category}: added {added} new images")
        print(f"{category}: queue size {len(queue)}")

    data["seen"] = data["seen"] + [
        url for url in seen if url not in data["seen"]
    ]

    return data, total_added


def main():
    print("Starting Gallery Automation Bot")

    # Load private storage
    data = load_data()

    # Collect images
    collected = collect_all()

    # Update queues
    data, total_added = update_queues(
        data,
        collected
    )

    # Save only when new images are found
    if total_added > 0:
        save_data(
            data,
            "Add newly collected gallery images"
        )

    print("--------------------------------")
    print("Collection completed")
    print("New images added:", total_added)

    for category, queue in data["queues"].items():
        print(category, ":", len(queue))

    print("--------------------------------")


if __name__ == "__main__":
    main()
