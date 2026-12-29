from dataclasses import dataclass, asdict

@dataclass
class StudyLog:
    topic: str
    hours: float
    cost: float

    def __post_init__(self):
        if not self.topic.strip():
            raise ValueError("Topic cannot be empty.")
        if self.hours <= 0:
            raise ValueError("Hours must be > 0.")
        if self.cost < 0:
            raise ValueError("Cost cannot be negative.")

    def to_dict(self) -> dict:
        return asdict(self)
