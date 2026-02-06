#!/usr/bin/env python3
"""
Step 1: Download RSS feeds from the provided list.
Reads URLs from rss_feeds.txt and saves XML files to data/feeds/
"""

import httpx
from pathlib import Path
import hashlib


def load_feed_urls(feeds_file: Path) -> list[str]:
    """Load RSS feed URLs from file."""
    with open(feeds_file, "r") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]


def download_feed(url: str, output_dir: Path) -> Path | None:
    """Download a single RSS feed and save to file."""
    try:
        # Create a safe filename from URL
        url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
        filename = f"feed_{url_hash}.xml"
        output_path = output_dir / filename

        response = httpx.get(url, timeout=30, follow_redirects=True)
        response.raise_for_status()

        with open(output_path, "wb") as f:
            f.write(response.content)

        print(f"✓ Downloaded: {url} -> {filename}")
        return output_path

    except Exception as e:
        print(f"✗ Failed to download {url}: {e}")
        return None


def main():
    # Paths
    project_root = Path(__file__).parent.parent
    feeds_file = project_root / "rss_feeds.txt"
    output_dir = project_root / "data" / "feeds"

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    # Load and download feeds
    urls = load_feed_urls(feeds_file)
    print(f"Found {len(urls)} feeds to download\n")

    downloaded = []
    for url in urls:
        result = download_feed(url, output_dir)
        if result:
            downloaded.append(result)

    print(f"\nDownloaded {len(downloaded)}/{len(urls)} feeds")


if __name__ == "__main__":
    main()

