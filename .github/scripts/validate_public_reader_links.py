#!/usr/bin/env python3
"""Validate the fixed public reader URL set before Lychee makes requests."""

from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
HOST = "alec-p-daschner.pages.dev"
APPROVED_URLS = frozenset({
    "https://alec-p-daschner.pages.dev/en/",
    "https://alec-p-daschner.pages.dev/af/",
    "https://alec-p-daschner.pages.dev/en/books/the-life-i-still-have/",
    "https://alec-p-daschner.pages.dev/af/books/die-lewe-wat-ek-nog-het/",
    "https://alec-p-daschner.pages.dev/en/books/under-the-tree/",
    "https://alec-p-daschner.pages.dev/af/books/onder-die-boom/",
    "https://alec-p-daschner.pages.dev/samples/the-life-i-still-have-sample.pdf",
    "https://alec-p-daschner.pages.dev/samples/die-lewe-wat-ek-nog-het-sample.pdf",
    "https://alec-p-daschner.pages.dev/samples/under-the-tree-sample.pdf",
    "https://alec-p-daschner.pages.dev/samples/onder-die-boom-sample.pdf",
})
README_URL = re.compile(r"(?:https?:)?//[^\s<>\"'()\[\]\x60]+", re.IGNORECASE)


def fail(message):
    print(f"Reader link guard: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    urls = (ROOT / ".github/public-reader-links.txt").read_text(
        encoding="utf-8"
    ).splitlines()
    if len(urls) != 10 or len(set(urls)) != 10:
        fail("the manifest must contain exactly 10 unique URL lines.")

    for url in urls:
        try:
            parsed = urlsplit(url)
        except ValueError:
            fail("a manifest URL cannot be parsed.")
        if (
            url != url.strip()
            or parsed.scheme != "https"
            or parsed.netloc != HOST
            or parsed.username is not None
            or parsed.password is not None
            or parsed.query
            or parsed.fragment
        ):
            fail("manifest URLs require the approved HTTPS host and no extra components.")

    if set(urls) != APPROVED_URLS:
        fail("the manifest differs from the approved reader URL set; human review required.")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    own_site_urls = set()
    for url in README_URL.findall(readme):
        try:
            hostname = urlsplit(url).hostname
        except ValueError:
            fail("a README URL cannot be parsed; human review required.")
        if (hostname or "").rstrip(".").lower() == HOST:
            own_site_urls.add(url)
    if own_site_urls != APPROVED_URLS:
        fail("README author-shop URLs differ from the approved set; human review required.")

    print("Reader link guard passed: 10 unique approved HTTPS URLs match README.")


if __name__ == "__main__":
    main()
