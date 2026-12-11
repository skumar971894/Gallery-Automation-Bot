
import time
import random

from storage import load_data, save_data
from discord_sender import send_image
from config import SUBCATEGORIES, MIN_INTERVAL, MAX_INTERVAL

MAX_DELIVERIES_PER_RUN = 1


def deliver_approved_images():

    data = load_data()
    approved = data.get("approved_queues", {})

    delivered = 0

    for category, settings in SUBCATEGORIES.items():

        if delivered >= MAX_DELIVERIES_PER_RUN:
            break

        if not settings.get("enabled"):
            continue

        queue = approved.get(category, [])

        if not isinstance(queue, list):
            raise ValueError(f"Invalid queue: {category}")

        while queue and delivered < MAX_DELIVERIES_PER_RUN:

            image_url = queue[0]

            try:
                success = send_image(category, image_url)

                if not success:
                    print(f"Delivery unsuccessful: {category}")
                    break

                queue.pop(0)

                try:
                    save_data(
                        data,
                        f"Delivered approved image from {category}"
                    )
                except Exception:
                    print("WARNING: Discord accepted the image,")
                    print("but storage update failed.")
                    raise

                delivered += 1

                print(f"Delivered successfully: {category}")

            except Exception as error:
                print(f"Delivery failed: {category}")
                print(type(error).__name__, str(error))
                break

            if queue and delivered < MAX_DELIVERIES_PER_RUN:
                time.sleep(
                    random.randint(MIN_INTERVAL, MAX_INTERVAL)
                )

    print("Total delivered:", delivered)


if __name__ == "__main__":
    deliver_approved_images()
