from core.domain import Episode
from typing import List, Tuple
import re

class EpisodeDeduplicator:
    @staticmethod
    def _normalize(text: str) -> str:
        if not text:
            return ""
        return re.sub(r'\s+', ' ', text.strip().lower())

    @staticmethod
    def _is_duplicate_match(a: Episode, b: Episode) -> bool:
        snA = EpisodeDeduplicator._normalize(a.series_name)
        snB = EpisodeDeduplicator._normalize(b.series_name)
        if snA != snB:
            return False

        tA = EpisodeDeduplicator._normalize(a.episode_title)
        tB = EpisodeDeduplicator._normalize(b.episode_title)

        match1 = (a.season_number == b.season_number and a.episode_number == b.episode_number)
        match2 = (a.season_number == 0 and b.season_number == 0 and a.episode_number == b.episode_number and tA == tB)
        match3 = (a.season_number == b.season_number and a.episode_number == 0 and b.episode_number == 0 and tA == tB)

        return match1 or match2 or match3

    @staticmethod
    def _resolve_conflict(previous: Episode, current: Episode) -> Episode:
        if previous.has_valid_air_date() and not current.has_valid_air_date(): return previous
        if not previous.has_valid_air_date() and current.has_valid_air_date(): return current

        if previous.has_known_title() and not current.has_known_title(): return previous
        if not previous.has_known_title() and current.has_known_title(): return current

        if previous.has_valid_season_and_episode() and not current.has_valid_season_and_episode(): return previous
        if not previous.has_valid_season_and_episode() and current.has_valid_season_and_episode(): return current

        return previous

    @staticmethod
    def deduplicate(episodes: List[Episode]) -> Tuple[List[Episode], int]:
        unique_processed: List[Episode] = []
        duplicates_count = 0

        for current in episodes:
            is_dup = False
            for i, existing in enumerate(unique_processed):
                if EpisodeDeduplicator._is_duplicate_match(existing, current):
                    is_dup = True
                    best = EpisodeDeduplicator._resolve_conflict(existing, current)
                    unique_processed[i] = best
                    duplicates_count += 1
                    break
            
            if not is_dup:
                unique_processed.append(current)

        return unique_processed, duplicates_count
