"""Data models to represent HarborPulse sparks and tasks."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional


@dataclass
class IdeaEntry:
    title: str
    summary: str
    category: str = "spark"
    effort: str = "unknown"
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    status: str = "parking"

    def to_dict(self) -> Dict[str, str]:
        return {
            "title": self.title,
            "summary": self.summary,
            "category": self.category,
            "effort": self.effort,
            "tags": ",".join(self.tags),
            "created_at": self.created_at.isoformat(),
            "status": self.status,
        }


@dataclass
class TaskEntry:
    headline: str
    description: str
    due: Optional[datetime] = None
    priority: str = "low"
    completed: bool = False

    def mark_done(self) -> None:
        self.completed = True


def summarize_entries(entries: List[IdeaEntry]) -> Dict[str, int]:
    summary: Dict[str, int] = {}
    for entry in entries:
        summary.setdefault(entry.category, 0)
        summary[entry.category] += 1
    return summary
