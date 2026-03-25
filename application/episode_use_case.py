from core.interfaces import EpisodeRepositoryInterface, ReportRepositoryInterface
from core.cleaner import EpisodeCleaner
from core.deduplicator import EpisodeDeduplicator
from core.domain import EpisodeProcessResult

class CleanEpisodesUseCase:
    def __init__(self, episode_repo: EpisodeRepositoryInterface, report_repo: ReportRepositoryInterface):
        self.episode_repo = episode_repo
        self.report_repo = report_repo

    def execute(self) -> None:
        total_incoming = 0
        total_discarded = 0
        
        valid_episodes = []

        for raw_episode in self.episode_repo.read_episodes():
            total_incoming += 1
            if EpisodeCleaner.is_invalid(raw_episode):
                total_discarded += 1
                continue
            
            clean_ep = EpisodeCleaner.clean(raw_episode)
            valid_episodes.append(clean_ep)

        unique_episodes, duplicates_count = EpisodeDeduplicator.deduplicate(valid_episodes)
        total_cleaned = len(unique_episodes)

        self.episode_repo.write_episodes(unique_episodes)
        
        result = EpisodeProcessResult(total_incoming, total_discarded, total_cleaned, duplicates_count)
        self.report_repo.write_report(result)
