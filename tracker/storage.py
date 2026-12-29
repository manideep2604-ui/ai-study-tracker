import json
from pathlib import Path

class JsonStorage:
    def __init__(self, path: str = "data/logs.json"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[dict]:
        if not self.path.exists():
            return []
        try:
            with self.path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, list) else []
        except json.JSONDecodeError:
            return []

    def save(self, logs: list[dict]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(logs, f, indent=2)
