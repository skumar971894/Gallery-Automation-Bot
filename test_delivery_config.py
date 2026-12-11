
import os

from config import SUBCATEGORIES
from storage import load_data


def main():
    print("Checking delivery configuration...")

    data = load_data()

    required_categories = [
        "category_a",
        "category_b",
        "category_c"
    ]

    for category in required_categories:

        if category not in SUBCATEGORIES:
            raise ValueError(f"Missing config: {category}")

        if category not in data["approved_queues"]:
            raise ValueError(f"Missing approved queue: {category}")

        settings = SUBCATEGORIES[category]
        secret_name = settings["webhook_secret"]

        if not os.environ.get(secret_name):
            raise ValueError(
                f"Missing webhook secret: {secret_name}"
            )

        print(f"{category}: configuration OK")

    print("All delivery configurations passed.")
    print("No images were downloaded or sent.")


if __name__ == "__main__":
    main()
