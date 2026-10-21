"""Pluggable state store backed by a local manifest."""

import json
from pathlib import Path


class ManifestStore:
    """A simple key/value store that writes one JSON document per key."""

    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def write(self, key, value):
        path = self.root / f"{key}.json"
        path.write_text(json.dumps(value, sort_keys=True), encoding="utf-8")

    def read(self, key):
        path = self.root / f"{key}.json"
        return json.loads(path.read_text(encoding="utf-8"))

    def write_many(self, items):
        """Write several keys while preparing the manifest once."""
        for key, value in items.items():
            self.write(key, value)
