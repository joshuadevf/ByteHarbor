"""Quick script to print a HarborPulse weekly digest."""

from pathlib import Path
from typing import Iterable

from harbor.models import summarize_entries
from harbor.storage import LocalStore


DEFAULT_STORE = Path.home() / ".harbor"


def print_digest(entries: Iterable) -> None:
    digest = summarize_entries(list(entries))
    if not digest:
        print("No entries yet. Capture one with `python -m harbor.cli new`.")
        return
    print("HarborPulse weekly digest")
    for category, count in sorted(digest.items()):
        print(f"  {category}: {count} entries")


def main(store_path: Path = DEFAULT_STORE) -> None:
    storage = LocalStore(store_path)
    print_digest(storage.list_entries())


if __name__ == "__main__":
    main()
