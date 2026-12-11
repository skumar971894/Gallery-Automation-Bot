
import base64
import json
import requests

from config import (
    STORAGE_REPO_OWNER,
    STORAGE_REPO_NAME,
    STORAGE_BRANCH,
    STORAGE_FILE,
    STORAGE_TOKEN
)

API_URL = "https://api.github.com"


def get_headers():
    if not STORAGE_TOKEN:
        raise RuntimeError("GALLERY_STORAGE_TOKEN is missing.")

    return {
        "Authorization": f"Bearer {STORAGE_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }


def get_file_url():
    if not STORAGE_REPO_OWNER:
        raise RuntimeError("STORAGE_REPO_OWNER is missing.")

    return (
        f"{API_URL}/repos/{STORAGE_REPO_OWNER}/"
        f"{STORAGE_REPO_NAME}/contents/{STORAGE_FILE}"
    )


def validate_data(data):
    if not isinstance(data, dict):
        raise ValueError("Invalid storage data.")

    for key in ("queues", "approved_queues"):
        if not isinstance(data.get(key), dict):
            raise ValueError(f"Invalid {key} structure.")

    if not isinstance(data.get("seen"), list):
        raise ValueError("Invalid seen structure.")

    return data


def load_data():
    response = requests.get(
        get_file_url(),
        headers=get_headers(),
        params={"ref": STORAGE_BRANCH},
        timeout=30
    )

    response.raise_for_status()

    file_data = response.json()
    decoded = base64.b64decode(file_data["content"])

    data = json.loads(decoded.decode("utf-8"))

    return validate_data(data)


def save_data(data, commit_message="Update gallery storage"):
    validate_data(data)

    response = requests.get(
        get_file_url(),
        headers=get_headers(),
        params={"ref": STORAGE_BRANCH},
        timeout=30
    )

    response.raise_for_status()
    current_file = response.json()

    encoded_content = base64.b64encode(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        ).encode("utf-8")
    ).decode("utf-8")

    payload = {
        "message": commit_message,
        "content": encoded_content,
        "sha": current_file["sha"],
        "branch": STORAGE_BRANCH
    }

    response = requests.put(
        get_file_url(),
        headers=get_headers(),
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return True
