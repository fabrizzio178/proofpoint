from abc import ABC, abstractmethod
from typing import Iterator, List
from core.domain import RawEpisode, Episode, EpisodeProcessResult

class EpisodeRepositoryInterface(ABC):
    @abstractmethod
    def read_episodes(self) -> Iterator[RawEpisode]:
        pass

    @abstractmethod
    def write_episodes(self, episodes: List[Episode]) -> None:
        pass

class ReportRepositoryInterface(ABC):
    @abstractmethod
    def write_report(self, result: EpisodeProcessResult) -> None:
        pass


class TextRepositoryInterface(ABC):
    @abstractmethod
    def read_lines(self) -> Iterator[str]:
        pass
