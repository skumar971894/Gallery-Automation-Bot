
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

from config import (
    SITE_URL,
    SUBCATEGORIES,
    MAX_GALLERIES_PER_RUN,
    MAX_IMAGES_PER_RUN
)

USER_AGENT = "GalleryAutomationBot/1.0"
REQUEST_TIMEOUT = 20

# Configure these selectors after choosing an authorized website.
SELECTORS = {
    "gallery_links": "a.gallery-link",
    "image_elements": "img",
    "pagination_links": "a.next"
}

session = requests.Session()
session.headers.update({
    "User-Agent": USER_AGENT
})


def get_robots_parser():
    robots_url = urljoin(SITE_URL, "/robots.txt")
    parser = RobotFileParser()
    parser.set_url(robots_url)

    try:
        parser.read()
    except Exception:
        raise RuntimeError(
            "Unable to verify robots.txt access permissions."
        )

    return parser


def fetch_page(url, robots):
    if not robots.can_fetch(USER_AGENT, url):
        print("Skipping disallowed URL:", url)
        return None

    response = session.get(
        url,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    return BeautifulSoup(
        response.text,
        "html.parser"
    )


def extract_links(soup, selector, base_url):
    links = []

    for element in soup.select(selector):
        href = element.get("href")

        if href:
            absolute_url = urljoin(base_url, href)

            if urlparse(absolute_url).scheme in ("http", "https"):
                links.append(absolute_url)

    return list(dict.fromkeys(links))


def extract_images(soup, base_url):
    images = []

    for element in soup.select(SELECTORS["image_elements"]):
        image_url = (
            element.get("data-src")
            or element.get("src")
        )

        if not image_url:
            continue

        absolute_url = urljoin(base_url, image_url)

        if urlparse(absolute_url).scheme in ("http", "https"):
            images.append(absolute_url)

    return list(dict.fromkeys(images))


def crawl_category(category_name, category_config, robots):
    if not category_config.get("enabled"):
        return []

    category_url = urljoin(
        SITE_URL.rstrip("/") + "/",
        category_config["path"].lstrip("/")
    )

    soup = fetch_page(category_url, robots)

    if soup is None:
        return []

    gallery_links = extract_links(
        soup,
        SELECTORS["gallery_links"],
        category_url
    )

    collected = []

    for gallery_url in gallery_links[:MAX_GALLERIES_PER_RUN]:

        gallery_soup = fetch_page(
            gallery_url,
            robots
        )

        if gallery_soup is None:
            continue

        collected.extend(
            extract_images(
                gallery_soup,
                gallery_url
            )
        )

        if len(collected) >= MAX_IMAGES_PER_RUN:
            break

    return list(dict.fromkeys(collected))[:MAX_IMAGES_PER_RUN]


def collect_all():
    if not SITE_URL.startswith(("https://", "http://")):
        raise ValueError("Configure SITE_URL first.")

    robots = get_robots_parser()

    results = {}

    for category_name, category_config in SUBCATEGORIES.items():

        results[category_name] = crawl_category(
            category_name,
            category_config,
            robots
        )

    return results
