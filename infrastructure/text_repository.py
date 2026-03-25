from core.interfaces import TextRepositoryInterface
from typing import Iterator

class TextRepository(TextRepositoryInterface):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def read_lines(self) -> Iterator[str]:
        with open(self.file_path, 'r', encoding='utf-8') as f:
            for line in f:
                yield line
