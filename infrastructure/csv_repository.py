import csv
from typing import Iterator, List
from core.interfaces import EpisodeRepositoryInterface
from core.domain import RawEpisode, Episode

class CsvRepository(EpisodeRepositoryInterface):
    def __init__(self, in_file_path: str, out_file_path: str):
        self.in_file_path = in_file_path
        self.out_file_path = out_file_path

    def read_episodes(self) -> Iterator[RawEpisode]:
        with open(self.in_file_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield RawEpisode(
                    series_name=row.get('Series Name', ''),
                    season_number=row.get('Season Number', ''),
                    episode_number=row.get('Episode Number', ''),
                    episode_title=row.get('Episode Title', ''),
                    air_date=row.get('Air Date', '')
                )

    def write_episodes(self, episodes: List[Episode]) -> None:
        with open(self.out_file_path, mode='w', encoding='utf-8', newline='') as f:
            fieldnames = ['Series Name', 'Season Number', 'Episode Number', 'Episode Title', 'Air Date']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for ep in episodes:
                writer.writerow({
                    'Series Name': ep.series_name,
                    'Season Number': ep.season_number,
                    'Episode Number': ep.episode_number,
                    'Episode Title': ep.episode_title,
                    'Air Date': ep.air_date
                })
