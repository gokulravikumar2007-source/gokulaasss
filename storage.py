"""JSON persistence helpers for students and courses."""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


def load_data(file_path=DATA_FILE):
    """Load records from JSON, returning empty collections if unavailable."""
    if not os.path.exists(file_path):
        return {"students": [], "courses": []}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("The data file must contain a JSON object.")
        data.setdefault("students", [])
        data.setdefault("courses", [])
        return data
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Warning: Could not read data file: {error}")
        return {"students": [], "courses": []}


def save_data(data, file_path=DATA_FILE):
    """Save all records to a formatted JSON file."""
    directory = os.path.dirname(os.path.abspath(file_path))
    os.makedirs(directory, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)