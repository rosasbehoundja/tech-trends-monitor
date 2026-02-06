#!/usr/bin/env python3
"""
Step 3: Filter news items by AI Coding Agents keywords.
Reads items.json and outputs filtered_items.json
Only keeps items from the last 3 days.
"""

import json
import re
from pathlib import Path
from html import unescape
from datetime import datetime, timedelta

# Maximum age of news items (in days)
MAX_AGE_DAYS = 3

# Keywords related to AI Coding Agents
KEYWORDS = [
    # Core concepts
    "ai coding agent",
    "ai coding assistant",
    "ai programming agent",
    "ai programming assistant",
    "code agent",
    "coding agent",
    "coding assistant",
    "agentic coding",
    "agentic ai",
    "autonomous coding",
    "autonomous developer",
    "ai developer",
    "ai programmer",
    "ai pair programming",
    "ai pair programmer",
    # Specific tools/products
    "github copilot",
    "copilot workspace",
    "cursor ai",
    "cursor editor",
    "devin ai",
    "cognition devin",
    "codeium",
    "tabnine",
    "amazon codewhisperer",
    "codewhisperer",
    "amazon q developer",
    "replit agent",
    "replit ghostwriter",
    "ghostwriter",
    "sourcegraph cody",
    "cody ai",
    "claude code",
    "claude coding",
    "codex",
    "openai codex",
    "aider",
    "continue.dev",
    "supermaven",
    "windsurf",
    "augment code",
    "google antigravity",
    "antigravity ai",
    "cline ai",
    "roo code",
    "zed ai",
    "codegpt",
    "gemini code assist",
    "gemini coding",
    # Related terms
    "llm coding",
    "llm programming",
    "code generation",
    "code completion",
    "automated coding",
    "ai code review",
    "ai code generation",
]



def strip_html(text: str) -> str:
    """Remove HTML tags and unescape entities."""
    clean = re.sub(r"<[^>]+>", " ", text)
    clean = unescape(clean)
    return clean.lower()


def matches_keywords(item: dict) -> bool:
    """Check if item matches any keyword."""
    # Combine title and summary for searching
    text = f"{item.get('title', '')} {item.get('summary', '')}"
    text = strip_html(text)

    for keyword in KEYWORDS:
        if keyword.lower() in text:
            return True
    return False


def is_recent(item: dict, max_age_days: int = MAX_AGE_DAYS) -> bool:
    """Check if item is within the specified age limit."""
    date_str = item.get("date")
    if not date_str:
        return False

    try:
        # Parse ISO format date
        item_date = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        # Remove timezone info for comparison
        if item_date.tzinfo:
            item_date = item_date.replace(tzinfo=None)

        cutoff_date = datetime.now() - timedelta(days=max_age_days)
        return item_date >= cutoff_date
    except (ValueError, TypeError):
        return False


def main():
    # Paths
    project_root = Path(__file__).parent.parent
    input_file = project_root / "data" / "items.json"
    output_file = project_root / "data" / "filtered_items.json"

    # Load items
    if not input_file.exists():
        print(f"Error: {input_file} not found. Run extract_items.py first.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        items = json.load(f)

    print(f"Loaded {len(items)} items\n")

    # Filter items by keywords AND date (must be recent)
    filtered = [item for item in items if matches_keywords(item) and is_recent(item)]

    # Save filtered items
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(filtered, f, indent=2, ensure_ascii=False)

    print(f"Filtered: {len(filtered)}/{len(items)} items match AI Coding Agents keywords (last {MAX_AGE_DAYS} days)")
    print(f"Output saved to: {output_file}")

    # Print matched items
    if filtered:
        print("\nMatched articles:")
        for item in filtered[:10]:  # Show first 10
            print(f"  - {item['title'][:80]}...")


if __name__ == "__main__":
    main()

