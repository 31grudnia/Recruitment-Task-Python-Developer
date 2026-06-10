from abc import ABC, abstractmethod
from pathlib import Path
from typing import Generator

from island_counter.models.grid import Grid


class BaseParser(ABC):
    """
    Abstract base class defining the dual-mode interface for all file parsers.
    Supports both full in-memory loading and memory-efficient streaming.
    """

    @abstractmethod
    def load_all(self, file_path: Path) -> Grid:
        """
        Loads the entire file and converts it into a Grid domain model.
        Used for standard execution path (Path A).
        """
        pass

    @abstractmethod
    def stream_rows(self, file_path: Path) -> Generator[list[int], None, None]:
        """
        Yields grid rows one by one directly from the file to save memory.
        Used for the streaming execution path (Path B).
        """
        pass