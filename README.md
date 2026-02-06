# AI Coding Agents - Technology Monitoring System

Automated RSS monitoring system that tracks news about AI Coding Agents and delivers email digests every 3 days.

## Overview

This system:
1. **Downloads** RSS feeds from configured sources
2. **Extracts** news items (Title, URL, Date, Summary)
3. **Filters** articles containing AI Coding Agents keywords (last 3 days only)
4. **Sends** an email digest with relevant news

## Project Structure

```
veille.technologique/
├── scripts/
│   ├── download_feeds.py   # Step 1: Download RSS feeds
│   ├── extract_items.py    # Step 2: Extract news items
│   ├── filter_items.py     # Step 3: Filter by keywords + date
│   └── send_email.py       # Step 4: Send email digest
├── data/                   # Generated at runtime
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

### Environment Variables

Create a `.env` file in the project root:

```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=your-email@gmail.com
FROM_NAME=AI Coding Agents Monitor
EMAIL_TO=recipient@example.com
```

### Running Locally

```bash
# Run all steps
uv run python scripts/download_feeds.py
uv run python scripts/extract_items.py
uv run python scripts/filter_items.py
uv run python scripts/send_email.py
```

## GitHub Actions Setup

The workflow runs automatically **every 3 days** at 8:00 AM UTC. It can also be triggered manually.

Configure these secrets in your GitHub repository settings:

| Secret | Description | Example |
|--------|-------------|---------|
| `SMTP_HOST` | SMTP server hostname | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP server port | `587` |
| `SMTP_USER` | SMTP username/email | `your-email@gmail.com` |
| `SMTP_PASSWORD` | SMTP password or app password | `xxxx xxxx xxxx xxxx` |
| `FROM_EMAIL` | Sender email address | `your-email@gmail.com` |
| `FROM_NAME` | Sender display name | `AI Coding Agents Monitor` |
| `EMAIL_TO` | Recipient email(s) | `user@example.com` |

### Gmail App Password

For Gmail, create an App Password:
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable 2-Factor Authentication
3. Generate an App Password for "Mail"

## Filtering

### Keywords

The filter searches for articles mentioning:

- **Core concepts**: AI coding agent, coding assistant, agentic coding, autonomous developer
- **Products**: GitHub Copilot, Cursor, Devin, Codeium, Tabnine, CodeWhisperer, Cody AI, Claude Code, Codex
- **Related terms**: code generation, LLM coding, AI code review

### Date Filter

Only articles from the **last 3 days** are included in the digest.

## Adding RSS Feeds

Edit `rss_feeds.txt` to add or remove RSS feed URLs (one per line):

```
https://example.com/rss.xml
https://another-site.com/feed.xml
```

## License

MIT
