from dataclasses import dataclass

@dataclass(frozen=True)
class Episode:
    series_name: str
    season_number: int
    episode_number: int
    episode_title: str
    air_date: str

    def has_valid_air_date(self) -> bool:
        return bool(self.air_date) and self.air_date.strip() != "" and self.air_date.strip().lower() != "unknown"

    def has_known_title(self) -> bool:
        return bool(self.episode_title) and self.episode_title.strip() != "" and self.episode_title.strip().lower() != "untitled episode"

    def has_valid_season_and_episode(self) -> bool:
        return self.season_number > 0 and self.episode_number > 0

@dataclass(frozen=True)
class RawEpisode:
    series_name: str
    season_number: str
    episode_number: str
    episode_title: str
    air_date: str

@dataclass
class EpisodeProcessResult:
    total_incoming: int
    total_discarded: int
    total_cleaned: int
    total_duplicates: int

@dataclass(frozen=True)
class WordFrequency:
    word: str
    frequency: int
