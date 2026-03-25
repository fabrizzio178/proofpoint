from core.interfaces import ReportRepositoryInterface
from core.domain import EpisodeProcessResult

class MarkdownRepository(ReportRepositoryInterface):
    def __init__(self, out_file_path: str):
        self.out_file_path = out_file_path
        
    def write_report(self, result: EpisodeProcessResult) -> None:
        content = f"""# Episode Processing Report
        
- **Total Incoming:** {result.total_incoming}
- **Total Discarded:** {result.total_discarded}
- **Total Duplicates Removed:** {result.total_duplicates}
- **Total Clean Final Records:** {result.total_cleaned}

### Resolution Strategy (Deduplication and Cleaning)
### Initial Cleaning (Sanitization)
I decided to handle corrupted data before even looking for duplicates:
- If `Series Name` is missing, or if the episode number, title, and air date are all missing at the same time, the record is immediately discarded because it provides no value for identification.
- For other empty or invalid fields, I applied safe default values (negative seasons to `0`, dates to `Unknown`, titles to `Untitled Episode`) to standardize the data and prevent exceptions downstream.

### Deduplication Logic
To determine if an episode was already in the list, I set up a cross-field validation. It is considered a duplicate if the series name matches (normalized to lowercase with no extra spaces) and one of these conditions is met:
1. They have the exact same season and episode number.
2. They have the same episode number and same title (ideal for when the season is 0 or missing).
3. They have the same season and same title (ideal for when the episode number is 0 or missing).

### Conflict Resolution
When two duplicate records collide, the system evaluates which one has better "quality" using this priority order:
1. The one with a real air date wins (over "Unknown").
2. If they tie, the one with a real title wins (over "Untitled Episode").
3. If they are still tied, the one with season and episode greater than 0 wins.
4. If they are identical in data quality, I keep the first one that appeared in the source file to respect the original order.
"""
        with open(self.out_file_path, 'w', encoding='utf-8') as f:
            f.write(content)