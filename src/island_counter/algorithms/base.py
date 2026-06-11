from abc import ABC, abstractmethod
from typing import Generator

from island_counter.models.grid import Grid


class BaseGridAlgorithm(ABC):
    """
    Abstract base class for algorithms that process a fully loaded Grid in-memory.
    Used for standard execution.
    """

    @abstractmethod
    def count_islands(self, grid: Grid) -> int:
        """
        Counts the number of islands in the given Grid.
        """
        pass


class BaseStreamAlgorithm(ABC):
    """
    Abstract base class for algorithms that process a stream of rows one by one.
    Used for memory-efficient streaming.
    """

    @abstractmethod
    def count_islands_stream(self, row_generator: Generator[list[int], None, None]) -> int:
        """
        Counts the number of islands by processing rows sequentially.
        """
        pass