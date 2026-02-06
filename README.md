# AI Coding Agents - Technology Monitoring System

Automated RSS monitoring system that tracks news about AI Coding Agents and delivers daily email digests.

## Overview

This system:
1. **Downloads** RSS feeds from configured sources
2. **Extracts** news items (Title, URL, Date, Summary)
3. **Filters** articles containing AI Coding Agents keywords
4. **Sends** a daily email digest with relevant news

## Project Structure

```
veille.technologique/
├── scripts/
│   ├── download_feeds.py   # Step 1: Download RSS feeds
│   ├── extract_items.py    # Step 2: Extract news items
│   ├── filter_items.py     # Step 3: Filter by keywords
│   └── send_email.py       # Step 4: Send email digest
├── data/
│   ├── feeds/              # Downloaded XML files
│   ├── items.json          # Extracted items
│   └── filtered_items.json # Filtered items
├── .github/workflows/
│   └── monitor.yml         # GitHub Actions workflow
├── rss_feeds.txt           # List of RSS feed URLs
├── pyproject.toml          # Project dependencies
└── README.md
```

## Setup

### Prerequisites
- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager

### Local Installation

```bash
# Install uv (if not installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync
```

### Running Locally

```bash
# Run all steps
uv run python scripts/download_feeds.py
uv run python scripts/extract_items.py
uv run python scripts/filter_items.py
uv run python scripts/send_email.py
```

Or run with email configuration:

```bash
export SMTP_USER="your-email@gmail.com"
export SMTP_PASSWORD="your-app-password"
export EMAIL_TO="recipient@example.com"
uv run python scripts/send_email.py
```

## GitHub Actions Setup

The workflow runs automatically every day at 8:00 AM UTC. To enable email sending, configure the following secrets in your GitHub repository:

| Secret | Description | Example |
|--------|-------------|---------|
| `SMTP_HOST` | SMTP server hostname | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP server port | `587` |
| `SMTP_USER` | SMTP username/email | `your-email@gmail.com` |
| `SMTP_PASSWORD` | SMTP password or app password | `xxxx xxxx xxxx xxxx` |
| `EMAIL_TO` | Recipient email(s), comma-separated | `user@example.com` |

### Gmail App Password

For Gmail, create an App Password:
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable 2-Factor Authentication
3. Generate an App Password for "Mail"

## Filtering Keywords

The filter script (`filter_items.py`) searches for articles mentioning:

- **Core concepts**: AI coding agent, coding assistant, agentic coding, autonomous developer
- **Products**: GitHub Copilot, Cursor, Devin, Codeium, Tabnine, Amazon CodeWhisperer, Cody AI, Claude, etc.
- **Related terms**: code generation, LLM coding, AI code review

## Adding RSS Feeds

Edit `rss_feeds.txt` to add or remove RSS feed URLs (one per line):

```
https://example.com/rss.xml
https://another-site.com/feed.xml
```

## License

MIT
