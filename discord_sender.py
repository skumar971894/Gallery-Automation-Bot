
import os
import requests
import tempfile

from config import (
    SUBCATEGORIES,
    MAX_IMAGE_SIZE,
    get_webhook
)

ALLOWED_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".webp", ".gif"
}


def download_image(image_url):
    response = requests.get(
        image_url,
        timeout=30,
        stream=True
    )
    response.raise_for_status()

    content_type = response.headers.get(
        "Content-Type", ""
    ).split(";")[0].lower()

    allowed_types = {
        "image/jpeg": ".jpg",
        "image/png": ".png",
        "image/webp": ".webp",
        "image/gif": ".gif"
    }

    if content_type not in allowed_types:
        raise ValueError("Unsupported image content type")

    extension = allowed_types[content_type]

    content_length = response.headers.get("Content-Length")

    if content_length and int(content_length) > MAX_IMAGE_SIZE:
        raise ValueError("Image exceeds maximum size")

    image_data = bytearray()

    for chunk in response.iter_content(8192):
        image_data.extend(chunk)

        if len(image_data) > MAX_IMAGE_SIZE:
            raise ValueError("Image exceeds maximum size")

    return bytes(image_data), extension


def send_image(category, image_url):
    settings = SUBCATEGORIES.get(category)

    if not settings or not settings.get("enabled"):
        return False

    webhook = get_webhook(
        settings["webhook_secret"]
    )

    if not webhook:
        raise RuntimeError(
            f"Missing Discord webhook for {category}"
        )

    image_data, extension = download_image(image_url)

    filename = f"gallery_image{extension}"

    response = requests.post(
        webhook,
        data={"content": ""},
        files={
            "files[0]": (
                filename,
                image_data,
                "application/octet-stream"
            )
        },
        timeout=60
    )

    response.raise_for_status()

    return True
