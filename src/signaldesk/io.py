"""Input loading for CSV and JSON feedback exports."""

import csv
import json
from pathlib import Path

from .models import Feedback


def load_feedback(path: Path) -> list[Feedback]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
    elif suffix == ".json":
        with path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
        rows = payload.get("feedback", []) if isinstance(payload, dict) else payload
        if not isinstance(rows, list):
            raise ValueError("JSON must be an array of objects or an object with a 'feedback' array")
    else:
        raise ValueError("input must be a .csv or .json file")

    items: list[Feedback] = []
    for index, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            continue
        normalized = {str(key).strip().lower(): value for key, value in row.items()}
        text = str(normalized.get("text") or "").strip()
        if not text:
            continue
        identifier = str(normalized.get("id") or f"F-{index:04d}").strip()
        items.append(Feedback(
            id=identifier,
            text=text,
            date=str(normalized.get("date") or "").strip(),
            source=str(normalized.get("source") or "").strip(),
        ))
    return items
