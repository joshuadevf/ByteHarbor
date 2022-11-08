"""Simple CLI for the HarborPulse solo tracker."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from .models import IdeaEntry, summarize_entries
from .storage import LocalStore


class HarborCLI:
    def __init__(self, storage_path: Path) -> None:
        self.storage = LocalStore(storage_path)

    def capture(self, title: str, summary: str, category: str, tags: Iterable[str]) -> IdeaEntry:
        entry = IdeaEntry(
            title=title.strip(),
            summary=summary.strip(),
            category=category.strip() if category else "spark",
            tags=[tag.strip() for tag in tags if tag.strip()],
        )
        self.storage.save_entry(entry)
        return entry

    def list_entries(self) -> Iterable[IdeaEntry]:
        return self.storage.list_entries()

    def digest(self) -> dict:
        entries = list(self.list_entries())
        return summarize_entries(entries)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="HarborPulse personal entry tracker")
    parser.add_argument("action", choices=["new", "list", "digest"], help="what to do")
    parser.add_argument("title", nargs="?", help="headline for the idea")
    parser.add_argument("summary", nargs="?", help="short summary")
    parser.add_argument("--category", default="spark", help="category for the entry")
    parser.add_argument("--tags", default="", help="comma-separated tags")
    parser.add_argument("--store", default=".harbor", help="override the storage directory")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    cli = HarborCLI(Path(args.store))
    if args.action == "new":
        if not args.title or not args.summary:
            raise SystemExit("title and summary are required when creating a new entry")
        entry = cli.capture(args.title, args.summary, args.category, args.tags.split(","))
        print(f"Captured idea: {entry.title} ({entry.category})")
    elif args.action == "list":
        for entry in cli.list_entries():
            status = f"[{entry.status}]" if entry.status else ""
            print(f"{entry.title} {status} - {entry.summary[:40]}".strip())
    else:
        digest = cli.digest()
        for category, count in digest.items():
            print(f"{category}: {count} entries")


if __name__ == "__main__":
    main()
