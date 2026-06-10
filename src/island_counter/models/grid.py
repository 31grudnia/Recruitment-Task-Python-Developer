class Grid:
    def __init__(self, raw_data: list[list[int]]) -> None:
        self._validate(raw_data)
        self._data = raw_data
        self.rows = len(raw_data)
        self.cols = len(raw_data[0]) if self.rows > 0 else 0


    def _validate(self, raw_data: list[list[int]]) -> None:
        if not raw_data or not isinstance(raw_data, list):
            raise ValueError("Input data must be a non-empty two-dimensional list.")

        expected_cols = len(raw_data[0])
        if expected_cols == 0:
            raise ValueError("Grid rows cannot be empty.")

        for row_idx, row in enumerate(raw_data):
            if not isinstance(row, list):
                raise ValueError(f"Row {row_idx} is not a valid list.")
            
            if len(row) != expected_cols:
                raise ValueError(
                    f"Inconsistent grid width. Row {row_idx} has a length of {len(row)} "
                    f"instead of the expected {expected_cols}."
                )
            
            for col_idx, value in enumerate(row):
                if value not in (0, 1):
                    raise ValueError(
                        f"Invalid value '{value}' at position ({row_idx}, {col_idx}). "
                        f"Only 0 (water) and 1 (land) are allowed."
                    )
            

    def is_within_bounds(self, row: int, col: int) -> bool:
            return 0 <= row < self.rows and 0 <= col < self.cols
    

    def is_land(self, row: int, col: int) -> bool:
            if not self.is_within_bounds(row, col):
                return False
            return self._data[row][col] == 1
                
                
    def get_neighbors(self, row: int, col: int, include_diagonals: bool = False) -> list[tuple[int, int]]:
            directions = [
                (-1, 0),  # up
                (1, 0),   # down
                (0, -1),  # left
                (0, 1)    # right
            ]

            if include_diagonals:
                directions.extend([
                    (-1, -1),  # top-left
                    (-1, 1),   # top-right
                    (1, -1),   # bottom-left
                    (1, 1)     # bottom-right
                ])

            neighbors = []
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc
                if self.is_within_bounds(new_row, new_col):
                    neighbors.append((new_row, new_col))
                    
            return neighbors