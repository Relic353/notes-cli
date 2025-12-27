#!/usr/bin/env python3

import argparse

import re
from datetime import date
from pathlib import Path

def slugify(text: str) -> str: 
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")

NOTES_DIR = Path.home() / ".notes"
INBOX_DIR = NOTES_DIR / "inbox"

def main():
    parser = argparse.ArgumentParser(prog="notes")
    sub = parser.add_subparsers(dest="command", required=True)

    new_cmd = sub.add_parser("new")
    new_cmd.add_argument("title")

    new_cmd.add_argument("--tags")

    list_cmd = sub.add_parser("list")

    args = parser.parse_args()

    INBOX_DIR.mkdir(parents=True, exist_ok=True)

    if args.command == "new":
        slug = slugify(args.title)
        filename = f"{slug}.md"
        path = INBOX_DIR / filename

        if path.exists():
            print("note exists!")
            return

        today = date.today().isoformat()
        tags = args.tags.split(",") if args.tags else []

        content = f"""---
title: {args.title}
date: {today}
tags: {tags}
---
"""

        path.write_text(content)
        print(f"utworzono: {path}")

    elif args.command == "list": 
        data = sorted(INBOX_DIR.glob("*.md"))
        for i, note in enumerate(data, start=1):
            print(f"{i}: {note.stem}")


if __name__ == "__main__": 
    main()
