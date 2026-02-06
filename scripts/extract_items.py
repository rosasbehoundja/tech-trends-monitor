#!/usr/bin/env python3
"""
Step 2: Extract news items from downloaded RSS feeds.
Parses XML files and outputs items to data/items.json
"""

import json
import feedparser
from pathlib import Path
from datetime import datetime
from typing import Any


def parse_feed(feed_path: Path) -> list[dict[str, Any]]:
    """Parse a single RSS feed file and extract items."""
    items = []

    try:
        feed = feedparser.parse(str(feed_path))

        for entry in feed.entries:
            # Extract date
            published = None
            if hasattr(entry, "published_parsed") and entry.published_parsed:
                published = datetime(*entry.published_parsed[:6]).isoformat()
            elif hasattr(entry, "updated_parsed") and entry.updated_parsed:
                published = datetime(*entry.updated_parsed[:6]).isoformat()

            # Extract summary
            summary = ""
            if hasattr(entry, "summary"):
                summary = entry.summary
            elif hasattr(entry, "description"):
                summary = entry.description

            item = {
                "title": entry.get("title", "No title"),
                "url": entry.get("link", ""),
                "date": published,
                "summary": summary,
                "source": feed.feed.get("title", "Unknown source"),
            }
            items.append(item)

        print(f"✓ Extracted {len(items)} items from {feed_path.name}")

    except Exception as e:
        print(f"✗ Failed to parse {feed_path}: {e}")

    return items


def main():
    # Paths
    project_root = Path(__file__).parent.parent
    feeds_dir = project_root / "data" / "feeds"
    output_file = project_root / "data" / "items.json"

    # Find all XML files
    feed_files = list(feeds_dir.glob("*.xml"))
    print(f"Found {len(feed_files)} feed files to parse\n")

    # Extract items from all feeds
    all_items = []
    for feed_path in feed_files:
        items = parse_feed(feed_path)
        all_items.extend(items)

    # Remove duplicates based on URL
    seen_urls = set()
    unique_items = []
    for item in all_items:
        if item["url"] and item["url"] not in seen_urls:
            seen_urls.add(item["url"])
            unique_items.append(item)

    # Sort by date (newest first)
    unique_items.sort(key=lambda x: x["date"] or "", reverse=True)

    # Save to JSON
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(unique_items, f, indent=2, ensure_ascii=False)

    print(f"\nExtracted {len(unique_items)} unique items -> {output_file}")


if __name__ == "__main__":
    main()

