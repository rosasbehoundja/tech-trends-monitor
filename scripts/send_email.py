#!/usr/bin/env python3
"""
Step 4: Send filtered news items by email.
Reads filtered_items.json and sends a digest email.
"""

import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path
from datetime import datetime
from html import unescape
import re

from dotenv import load_dotenv

# Load .env file from project root
load_dotenv(Path(__file__).parent.parent / ".env")


def strip_html(text: str) -> str:
    """Remove HTML tags and unescape entities."""
    clean = re.sub(r"<[^>]+>", " ", text)
    clean = unescape(clean)
    # Normalize whitespace
    clean = re.sub(r"\s+", " ", clean).strip()
    return clean


def format_email_html(items: list[dict]) -> str:
    """Format items as HTML email."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                line-height: 1.6;
                color: #1a1a1a;
                background-color: #f8f9fa;
            }
            .container {
                max-width: 640px;
                margin: 0 auto;
                background: #ffffff;
            }
            .header {
                background: #0f172a;
                color: #ffffff;
                padding: 40px 32px;
                text-align: center;
            }
            .header h1 {
                font-size: 24px;
                font-weight: 700;
                letter-spacing: -0.5px;
                margin-bottom: 8px;
            }
            .header p {
                font-size: 14px;
                color: #94a3b8;
                font-weight: 400;
            }
            .content {
                padding: 32px;
            }
            .summary-bar {
                background: #f1f5f9;
                border-radius: 8px;
                padding: 16px 20px;
                margin-bottom: 24px;
                font-size: 14px;
                color: #475569;
            }
            .summary-bar strong {
                color: #0f172a;
            }
            .item {
                border-bottom: 1px solid #e2e8f0;
                padding: 20px 0;
            }
            .item:last-child {
                border-bottom: none;
            }
            .title {
                font-size: 16px;
                font-weight: 600;
                margin-bottom: 8px;
                line-height: 1.4;
            }
            .title a {
                color: #0f172a;
                text-decoration: none;
            }
            .title a:hover {
                color: #3b82f6;
            }
            .meta {
                font-size: 12px;
                color: #64748b;
                margin-bottom: 10px;
                display: flex;
                gap: 16px;
            }
            .meta span {
                display: inline-flex;
                align-items: center;
                gap: 4px;
            }
            .summary-text {
                font-size: 14px;
                color: #475569;
                line-height: 1.6;
            }
            .empty-state {
                text-align: center;
                padding: 48px 24px;
                color: #64748b;
            }
            .footer {
                background: #f8fafc;
                padding: 24px 32px;
                text-align: center;
                border-top: 1px solid #e2e8f0;
            }
            .footer p {
                font-size: 12px;
                color: #94a3b8;
                margin: 4px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>AI Coding Agents</h1>
                <p>Technology Watch Newsletter</p>
            </div>
            <div class="content">
    """

    if not items:
        html += """
            <div class="empty-state">
                <p>No new articles matching AI Coding Agents keywords in the last 3 days.</p>
            </div>
        """
    else:
        html += f'<div class="summary-bar"><strong>{len(items)}</strong> relevant article{"s" if len(items) > 1 else ""} found</div>'
        for item in items:
            title = item.get("title", "No title")
            url = item.get("url", "#")
            date = item.get("date", "Unknown date")
            summary = strip_html(item.get("summary", ""))[:250]
            source = item.get("source", "Unknown")

            if date and "T" in date:
                date = date.split("T")[0]

            html += f"""
                <div class="item">
                    <div class="title"><a href="{url}">{title}</a></div>
                    <div class="meta">
                        <span>{date}</span>
                        <span>{source}</span>
                    </div>
                    <div class="summary-text">{summary}...</div>
                </div>
            """

    html += f"""
            </div>
            <div class="footer">
                <p>Generated on {datetime.now().strftime('%B %d, %Y at %H:%M UTC')}</p>
                <p>AI Coding Agents Monitoring System</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html


def format_email_text(items: list[dict]) -> str:
    """Format items as plain text email."""
    text = "🤖 AI Coding Agents News\n"
    text += "=" * 50 + "\n\n"

    if not items:
        text += "No new articles matching AI Coding Agents keywords today.\n"
    else:
        text += f"Found {len(items)} relevant articles:\n\n"
        for item in items:
            title = item.get("title", "No title")
            url = item.get("url", "")
            date = item.get("date", "Unknown")
            summary = strip_html(item.get("summary", ""))[:200]

            if date and "T" in date:
                date = date.split("T")[0]

            text += f"📰 {title}\n"
            text += f"   Date: {date}\n"
            text += f"   URL: {url}\n"
            text += f"   {summary}...\n\n"

    text += "-" * 50 + "\n"
    text += f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}\n"
    return text


def send_email(items: list[dict]):
    """Send email with filtered items."""
    # Get credentials from environment
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.environ.get("SMTP_PORT", "587"))
    smtp_user = os.environ.get("SMTP_USER")
    smtp_password = os.environ.get("SMTP_PASSWORD")
    from_email = os.environ.get("FROM_EMAIL", smtp_user)
    from_name = os.environ.get("FROM_NAME", "AI Coding Agents Monitor")
    email_to = os.environ.get("EMAIL_TO")

    if not all([smtp_user, smtp_password, email_to]):
        print("Error: Missing email configuration.")
        print("Please set SMTP_USER, SMTP_PASSWORD, and EMAIL_TO environment variables.")
        print("\nPreview of email content:")
        print(format_email_text(items))
        return False

    # Create message
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"🤖 AI Coding Agents News - {datetime.now().strftime('%Y-%m-%d')}"
    msg["From"] = f"{from_name} <{from_email}>"
    msg["To"] = email_to

    # Attach both plain text and HTML versions
    text_part = MIMEText(format_email_text(items), "plain", "utf-8")
    html_part = MIMEText(format_email_html(items), "html", "utf-8")
    msg.attach(text_part)
    msg.attach(html_part)

    # Send email
    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.sendmail(smtp_user, email_to.split(","), msg.as_string())
        print(f"✓ Email sent successfully to {email_to}")
        return True
    except Exception as e:
        print(f"✗ Failed to send email: {e}")
        return False


def main():
    # Paths
    project_root = Path(__file__).parent.parent
    input_file = project_root / "data" / "filtered_items.json"

    # Load filtered items
    if not input_file.exists():
        print(f"Error: {input_file} not found. Run filter_items.py first.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        items = json.load(f)

    print(f"Loaded {len(items)} filtered items")

    # Send email
    send_email(items)


if __name__ == "__main__":
    main()

