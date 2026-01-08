from dataclasses import dataclass

@dataclass
class Video:
    title: str
    views: int
    channel: str
    published_at: str
    link: str
    score: float = 0.0

