"""JSON file handling utilities for the Cinema Ticket Booking System.

Every module (movies, customers and, later, bookings) reads and writes its data
through this single file so there is only ONE storage system in the project.

Safety features
---------------
* Missing or empty JSON files are treated as an empty list (no crash).
* A corrupted JSON file is copied to ``<name>.corrupt_<timestamp>`` BEFORE it is
  treated as empty, so existing data is never silently destroyed.
* Writes are atomic (temp file + ``os.replace``) so a crash cannot leave a
  half-written file.
* ``add_record`` refuses to overwrite a record that has the same ID.
"""

import json
import os
import re
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

MOVIES_FILE = "movies.json"
CUSTOMERS_FILE = "customers.json"
BOOKINGS_FILE = "bookings.json"


class DataFileError(Exception):
    """Raised when a JSON data file cannot be read or written safely."""


def get_data_path(filename):
    """Return the full path of a file inside the data folder."""
    return Path(DATA_DIR) / filename


def ensure_data_files():
    """Create the data folder and any missing/empty JSON file (as an empty list)."""
    Path(DATA_DIR).mkdir(parents=True, exist_ok=True)
    for filename in (MOVIES_FILE, CUSTOMERS_FILE, BOOKINGS_FILE):
        path = get_data_path(filename)
        if not path.exists() or path.stat().st_size == 0:
            save_records(filename, [])


def _backup_corrupt_file(path):
    """Keep a copy of an unreadable data file so nothing is lost."""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = path.with_name(f"{path.name}.corrupt_{stamp}")
    try:
        shutil.copy2(path, backup)
    except OSError as exc:
        raise DataFileError(f"Could not back up damaged file {path.name}: {exc}") from exc


def load_records(filename):
    """Return the list of records stored in ``filename`` (always a list of dicts)."""
    path = get_data_path(filename)
    if not path.exists():
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise DataFileError(f"Could not read {filename}: {exc}") from exc
    if not text.strip():
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        _backup_corrupt_file(path)
        return []
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        _backup_corrupt_file(path)
        return []
    return data


def save_records(filename, records):
    """Write ``records`` to ``filename`` atomically."""
    path = get_data_path(filename)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, temp_name = tempfile.mkstemp(dir=path.parent, prefix=path.stem + "_", suffix=".tmp")
    except OSError as exc:
        raise DataFileError(f"Could not prepare {filename} for saving: {exc}") from exc
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(records, handle, indent=4, ensure_ascii=False)
        os.replace(temp_name, path)
    except (OSError, TypeError, ValueError) as exc:
        try:
            os.remove(temp_name)
        except OSError:
            pass
        raise DataFileError(f"Could not save {filename}: {exc}") from exc


def generate_next_id(prefix, records, id_key, width=3):
    """Return the next unique ID such as ``MOV-001`` (highest existing number + 1)."""
    pattern = re.compile(rf"^{re.escape(prefix)}-(\d+)$")
    highest = 0
    for record in records:
        match = pattern.match(str(record.get(id_key, "")))
        if match:
            highest = max(highest, int(match.group(1)))
    return f"{prefix}-{highest + 1:0{width}d}"


def find_record(filename, id_key, id_value):
    """Return the record whose ``id_key`` equals ``id_value`` or ``None``."""
    for record in load_records(filename):
        if record.get(id_key) == id_value:
            return record
    return None


def add_record(filename, record, id_key):
    """Append a record. Refuses to overwrite an existing record with the same ID."""
    records = load_records(filename)
    if any(item.get(id_key) == record.get(id_key) for item in records):
        raise DataFileError(f"A record with {id_key} '{record.get(id_key)}' already exists.")
    records.append(record)
    save_records(filename, records)


def update_record(filename, id_key, id_value, updated_record):
    """Replace the record with the given ID (the ID itself never changes).

    Returns True if the record was found and updated, otherwise False.
    """
    records = load_records(filename)
    for index, record in enumerate(records):
        if record.get(id_key) == id_value:
            new_record = dict(updated_record)
            new_record[id_key] = id_value
            records[index] = new_record
            save_records(filename, records)
            return True
    return False


def delete_record(filename, id_key, id_value):
    """Delete the record with the given ID. Returns True if something was deleted."""
    records = load_records(filename)
    remaining = [record for record in records if record.get(id_key) != id_value]
    if len(remaining) == len(records):
        return False
    save_records(filename, remaining)
    return True


def count_references(filename, id_key, id_value):
    """Count records in ``filename`` whose ``id_key`` equals ``id_value``.

    Used to stop a movie or customer from being deleted while bookings use it.
    """
    return sum(1 for record in load_records(filename) if record.get(id_key) == id_value)
