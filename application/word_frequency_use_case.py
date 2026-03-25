from core.interfaces import TextRepositoryInterface
import re
from collections import Counter

class WordFrequencyUseCase:
    def __init__(self, text_repo: TextRepositoryInterface):
        self.text_repo = text_repo

    def execute(self) -> None:
        pattern = re.compile(r'[a-zA-Z0-9]+')
        counter = Counter()

        for line in self.text_repo.read_lines():
            words = pattern.findall(line)
            counter.update((w.lower() for w in words))

        top_10 = counter.most_common(10)
        
        print("\n====== Top 10 Palabra Frecuencias ======")
        print(f"{'Palabra':<20} | Frecuencia")
        print("-" * 38)
        for word, freq in top_10:
            print(f"{word:<20} | {freq}")
        print("========================================\n")
