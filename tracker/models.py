from dataclasses import dataclass


@dataclass
class StudyLog:
    topic: str
    hours: float
    cost: float = 0.0

    def __post_init__(self) -> None:
        clean_topic = self.topic.strip()
        if not clean_topic:
            raise ValueError("Topic cannot be empty.")
        if self.hours <= 0:
            raise ValueError("Hours must be greater than 0.")
        if self.cost < 0:
            raise ValueError("Cost cannot be negative.")
        self.topic = clean_topic
        self.hours = float(self.hours)
        self.cost = float(self.cost)

    def to_dict(self) -> dict:
        return {
            "topic": self.topic,
            "hours": self.hours,
            "cost": self.cost,
        }
