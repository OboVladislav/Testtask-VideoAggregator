from abc import ABC, abstractmethod
from src.model import Video


class BaseReport(ABC):
    title: str

    @abstractmethod
    def build(self, metrics: list[Video]) -> list[Video]:
        pass
