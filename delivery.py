
import time
import random

from storage import load_data, save_data
from discord_sender import send_image
from config import SUBCATEGORIES, MIN_INTERVAL, MAX_INTERVAL


def deliver_approved_images():
    data = load_data()

    approved = data.setdefault("approved_queues", {})

    delivered = 0

    for category, settings in SUBCATEGORIES.items():

        if not settings.get("enabled"):
            continue

        queue = approved.setdefault(category, [])

        while queue:

            image_url = queue[0]

            try:
                success = send_image(category, image_url)

                if success:
                    queue.pop(0)
                    delivered += 1

                    save_data(
                        data,
                        f"Delivered approved image from {category}"
                    )

                    print(f"Delivered: {category}")

            except Exception as error:
                print(f"Delivery failed: {category}")
                print(type(error).__name__, str(error))
                break

            if queue:
                time.sleep(
                    random.randint(
                        MIN_INTERVAL,
                        MAX_INTERVAL
                    )
                )

    print("Total delivered:", delivered)


if __name__ == "__main__":
    deliver_approved_images()
