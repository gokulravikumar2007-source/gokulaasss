"""Unit tests for JSON persistence."""

import json
import os
import tempfile
import unittest
from storage import load_data, save_data


class StorageTests(unittest.TestCase):
    def test_save_and_load_data(self):
        data = {"students": [{"id": 1, "name": "Arun", "age": 20, "courses": []}],
                "courses": [{"id": 1, "name": "Python", "students": []}]}
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "data.json")
            save_data(data, path)
            self.assertEqual(load_data(path), data)

    def test_missing_file_returns_empty_collections(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "missing.json")
            self.assertEqual(load_data(path), {"students": [], "courses": []})


if __name__ == "__main__":
    unittest.main()