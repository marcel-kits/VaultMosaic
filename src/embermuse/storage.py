"""Very simple JSON-backed storage for EmberMuse entries."""

from __future__ import annotations

import json
import pathlib
from datetime import datetime
from typing import Iterable

ENTRY_FILE = pathlib.Path.home() / ".embermuse" / "entries.json"


def ensure_dir(path: pathlib.Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def write_entries(entries: Iterable[dict]) -> None:
    ensure_dir(ENTRY_FILE)
    with ENTRY_FILE.open("w", encoding="utf-8") as handle:
        json.dump(list(entries), handle, indent=2)


def read_entries() -> list[dict]:
    if not ENTRY_FILE.exists():
        return []
    return json.loads(ENTRY_FILE.read_text(encoding="utf-8"))


def append_entry(note: str, tags: list[str], energy: int) -> dict:
    now = datetime.utcnow().isoformat()
    current = read_entries()
    entry = {
        "note": note,
        "tags": tags,
        "energy": energy,
        "logged_at": now,
    }
    write_entries([*current, entry])
    return entry
