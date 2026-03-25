from core.domain import RawEpisode, Episode

class EpisodeCleaner:
    @staticmethod
    def is_invalid(raw: RawEpisode) -> bool:
        if not raw.series_name or not raw.series_name.strip():
            return True
        missing_ep_num = not raw.episode_number or not raw.episode_number.strip()
        missing_title = not raw.episode_title or not raw.episode_title.strip()
        missing_air = not raw.air_date or not raw.air_date.strip()
        
        if missing_ep_num and missing_title and missing_air:
            return True
            
        return False

    @staticmethod
    def clean(raw: RawEpisode) -> Episode:
        season = EpisodeCleaner._parse_int(raw.season_number)
        episode_num = EpisodeCleaner._parse_int(raw.episode_number)
        
        title = raw.episode_title.strip() if raw.episode_title and raw.episode_title.strip() else "Untitled Episode"
        air_date = raw.air_date.strip() if raw.air_date and raw.air_date.strip() else "Unknown"

        return Episode(
            series_name=raw.series_name.strip(),
            season_number=season,
            episode_number=episode_num,
            episode_title=title,
            air_date=air_date
        )

    @staticmethod
    def _parse_int(val: str) -> int:
        if not val or not val.strip():
            return 0
        try:
            parsed = int(val.strip())
            return parsed if parsed >= 0 else 0
        except ValueError:
            return 0
