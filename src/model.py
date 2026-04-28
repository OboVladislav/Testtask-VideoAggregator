from dataclasses import dataclass


@dataclass
class Video:
    title: str
    ctr: float
    retention_rate: int
    views: int
    likes: int
    avg_watch_time: float
