"""Lightweight persistence layer for HarborPulse."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .models import IdeaEntry


class LocalStore:
    def __init__(self, base_dir: Path) -> None:
        self.base_dir = base_dir
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.file_path = self.base_dir / "harbor_pulse.json"
        self._entries: List[IdeaEntry] = self._load_entries()

    def _load_entries(self) -> List[IdeaEntry]:
        if not self.file_path.exists():
            return []
        raw = json.loads(self.file_path.read_text(encoding="utf-8"))
        return [self._entry_from_blob(blob) for blob in raw]

    def _entry_from_blob(self, blob: dict) -> IdeaEntry:
        return IdeaEntry(
            title=blob.get("title", ""),
            summary=blob.get("summary", ""),
            category=blob.get("category", "spark"),
            effort=blob.get("effort", "unknown"),
            tags=blob.get("tags", "").split(",") if blob.get("tags") else [],
            status=blob.get("status", "parking"),
        )

    def save_entry(self, entry: IdeaEntry) -> None:
        self._entries.append(entry)
        self._flush()

    def list_entries(self) -> List[IdeaEntry]:
        return list(self._entries)

    def _flush(self) -> None:
        serializable = [entry.to_dict() for entry in self._entries]
        self.file_path.write_text(json.dumps(serializable, indent=2), encoding="utf-8")
