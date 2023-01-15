from pathlib import Path

from harbor.models import IdeaEntry
from harbor.storage import LocalStore


def test_store_writes_entries(tmp_path: Path) -> None:
    store = LocalStore(tmp_path)
    entry = IdeaEntry(title="debug spark", summary="testing the save path.")
    store.save_entry(entry)

    entries = store.list_entries()
    assert len(entries) == 1
    assert entries[0].title == "debug spark"
