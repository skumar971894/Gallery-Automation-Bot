
import os

# ==================================
# WEBSITE CONFIGURATION
# ==================================

SITE_URL = "https://YOUR-AUTHORIZED-SITE.com"

# ==================================
# CATEGORY CONFIGURATION
# ==================================

SUBCATEGORIES = {

    "category_a": {
        "enabled": True,
        "path": "/category/category-a/",
        "webhook_secret": "DISCORD_WEBHOOK_A",
        "target_stock": 100,
        "minimum_stock": 20
    },

    "category_b": {
        "enabled": True,
        "path": "/category/category-b/",
        "webhook_secret": "DISCORD_WEBHOOK_B",
        "target_stock": 100,
        "minimum_stock": 20
    },

    "category_c": {
        "enabled": True,
        "path": "/category/category-c/",
        "webhook_secret": "DISCORD_WEBHOOK_C",
        "target_stock": 100,
        "minimum_stock": 20
    }

}

# ==================================
# DELIVERY SETTINGS
# ==================================

MIN_INTERVAL = 300
MAX_INTERVAL = 600

# ==================================
# IMAGE SETTINGS
# ==================================

MAX_IMAGE_SIZE = 8 * 1024 * 1024

SUPPORTED_FORMATS = [
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif"
]

MAX_GALLERIES_PER_RUN = 20
MAX_IMAGES_PER_RUN = 50

# ==================================
# DISCORD WEBHOOK ACCESS
# ==================================

def get_webhook(secret_name):
    return os.environ.get(secret_name)


# ==================================
# PRIVATE STORAGE REPOSITORY
# ==================================

STORAGE_REPO_OWNER = os.environ.get("STORAGE_REPO_OWNER", "")
STORAGE_REPO_NAME = "Gallery-Bot-Private-Data"
STORAGE_BRANCH = "main"
STORAGE_FILE = "data.json"

STORAGE_TOKEN = os.environ.get("GALLERY_STORAGE_TOKEN")

