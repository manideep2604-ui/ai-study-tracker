from .models import StudyLog
from .storage import JsonStorage
from .analytics import summarize_logs

class TrackerService:
    def __init__(self, storage: JsonStorage | None = None):
        self.storage = storage or JsonStorage()
        self.logs: list[dict] = self.storage.load()

    def add_log(self, topic: str, hours: float, cost: float) -> dict:
        entry = StudyLog(topic=topic, hours=hours, cost=cost).to_dict()
        self.logs.append(entry)
        self.storage.save(self.logs)
        return entry

    def get_summary(self) -> dict:
        return summarize_logs(self.logs)
