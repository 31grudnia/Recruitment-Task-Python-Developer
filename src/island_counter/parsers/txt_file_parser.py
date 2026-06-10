from pathlib import Path
from typing import Generator

from island_counter.models.grid import Grid
from island_counter.parsers.base import BaseParser


class TextParser(BaseParser):


    def load_all(self, file_path: Path) -> Grid:
        raw_data = list(self.stream_rows(file_path))

        if not raw_data:
            raise ValueError("The text file is empty or contains no valid grid rows.")

        return Grid(raw_data)


    def stream_rows(self, file_path: Path) -> Generator[list[int], None, None]:
        if not file_path.exists():
            raise FileNotFoundError(f"The file at '{file_path}' does not exist.")

        expected_cols = None
        try:
            with open(file_path, "r", encoding="ascii") as file:
                for line_idx, line in enumerate(file):
                    
                    stripped_line = line.strip()
                    if not stripped_line:
                        continue

                    parts = stripped_line.split()
                    if len(parts) == 1 and len(stripped_line) > 1:
                        parts = list(stripped_line)

                    try:
                        row = [int(char) for char in parts]
                    except ValueError as e:
                        raise ValueError(
                            f"Invalid non-integer character found at line {line_idx + 1} "
                            f"of the text file."
                        ) from e

                    # Validation On-Fly
                    for val in row:
                        if val not in (0, 1):
                            raise ValueError(
                                f"Invalid value '{val}' at line {line_idx + 1}. "
                                f"Only 0 and 1 are allowed."
                            )

                    if expected_cols is None:
                        expected_cols = len(row)  # The first row sets the expected width
                    elif len(row) != expected_cols:
                        raise ValueError(
                            f"Inconsistent row length at line {line_idx + 1}. "
                            f"Expected {expected_cols}, got {len(row)}."
                        )

                    yield row

        except UnicodeDecodeError as e:
            raise ValueError(
                f"The file '{file_path.name}' contains invalid non-ASCII characters or binary data. "
                f"Encoding error: {e}"
            ) from e
        except OSError as e:
            raise ValueError(f"Failed to read the file due to an I/O error: {e}") from e