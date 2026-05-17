"""
In-memory store — works out of the box with dummy credentials.
Replace each method body with Supabase queries once real credentials are set.
"""

from uuid import uuid4
from datetime import datetime, timezone
from typing import Any


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _record(data: dict) -> dict:
    return {"id": str(uuid4()), "created_at": _now(), **data}


# ── In-memory stores ──────────────────────────────────────────────────────────

_store: dict[str, dict[str, Any]] = {
    "businesses": {},
    "agents": {},
    "appointments": {},
    "conversations": {},
    "services": {},
    "faqs": {},
    "widgets": {},
    "websites": {},
    "notifications": {},
    "patients": {},
}


# ── Generic CRUD helpers ──────────────────────────────────────────────────────

def db_create(table: str, data: dict) -> dict:
    record = _record(data)
    _store[table][record["id"]] = record
    return record


def db_get(table: str, record_id: str) -> dict | None:
    return _store[table].get(record_id)


def db_list(table: str, filters: dict | None = None) -> list[dict]:
    rows = list(_store[table].values())
    if filters:
        for key, val in filters.items():
            rows = [r for r in rows if r.get(key) == val]
    return rows


def db_update(table: str, record_id: str, data: dict) -> dict | None:
    record = _store[table].get(record_id)
    if not record:
        return None
    record.update({k: v for k, v in data.items() if v is not None})
    return record


def db_delete(table: str, record_id: str) -> bool:
    return _store[table].pop(record_id, None) is not None
