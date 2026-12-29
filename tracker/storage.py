import json
from pathlib import Path


class JsonStorage:
    def __init__(self, path: str = "data/logs.json") -> None:
        self.path = Path(path)

    def load(self) -> list[dict]:
        if not self.path.exists():
            return []
        try:
            raw = self.path.read_text(encoding="utf-8").strip()
            if not raw:
                return []
            data = json.loads(raw)
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def save(self, logs: list[dict]) -> None:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(logs, indent=2), encoding="utf-8")
        except OSError as exc:
            raise RuntimeError(f"Failed to save logs: {exc}") from exe
