"""File organizing helpers."""

from __future__ import annotations

import datetime as _dt
import os
from collections import defaultdict


class FileOrganizerError(ValueError):
    """Raised when file organizer input is invalid."""


def organize_files(directory: str) -> dict[str, object]:
    if not os.path.isdir(directory):
        raise FileOrganizerError(f"Directory does not exist: {directory}")

    moved_count = 0
    grouped_files: dict[str, list[str]] = defaultdict(list)

    for entry in os.listdir(directory):
        source_path = os.path.join(directory, entry)
        if not os.path.isfile(source_path):
            continue

        extension = os.path.splitext(entry)[1].lower().lstrip(".") or "no_extension"
        destination_dir = os.path.join(directory, extension)
        os.makedirs(destination_dir, exist_ok=True)

        destination_path = _unique_destination_path(destination_dir, entry)
        os.rename(source_path, destination_path)
        grouped_files[extension].append(os.path.basename(destination_path))
        moved_count += 1

    return {
        "directory": directory,
        "moved_count": moved_count,
        "groups": dict(grouped_files),
        "timestamp": _dt.datetime.now().isoformat(timespec="seconds"),
    }


def _unique_destination_path(destination_dir: str, filename: str) -> str:
    base_name, extension = os.path.splitext(filename)
    candidate_path = os.path.join(destination_dir, filename)
    counter = 1

    while os.path.exists(candidate_path):
        candidate_path = os.path.join(destination_dir, f"{base_name}_{counter}{extension}")
        counter += 1

    return candidate_path
