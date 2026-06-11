from typing import Generator

from island_counter.algorithms import StreamingUnionFind


def _to_generator(matrix: list[list[int]]) -> Generator[list[int], None, None]:
    """
    Helper function to convert a standard 2D list
    into a generator of rows to simulate a stream.
    """
    for row in matrix:
        yield row


def test_streaming_uf_diagonal_checkerboard() -> None:
    """
    A checkerboard pattern of land cells must merge into a single island.
    """
    matrix = [
        [1, 0, 1],
        [0, 1, 0],
        [1, 0, 1]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    
    assert result == 1


def test_streaming_uf_diagonal_separated_clusters() -> None:
    """
    Tests a grid containing two separate clusters.
    One cluster connects diagonally, while the other is completely isolated.
    """
    matrix = [
        [1, 1, 0, 0],
        [1, 1, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 0, 1]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    
    assert result == 2


def test_streaming_uf_no_land() -> None:
    """Tests an empty grid containing only water (0s)."""
    matrix = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    
    assert result == 0


def test_streaming_uf_entire_grid_land() -> None:
    """Tests a grid where every single cell is land (1s)."""
    matrix = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    
    assert result == 1


def test_streaming_uf_horizontal() -> None:
    """Tests a grid where there is only one row"""
    matrix = [
        [1, 0, 1]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    
    assert result == 2


def test_streaming_uf_vertical() -> None:
    """Tests a grid where there is only one column"""
    matrix = [
        [1], 
        [1], 
        [0]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    
    assert result == 1

    def test_streaming_uf_u_shape():
        """Tests where grid is U shape"""
        matrix = [
            [1, 0, 0, 1],
            [1, 0, 0, 1],
            [1, 0, 0, 1],
            [1, 1, 1, 1]
        ]
        algorithm = StreamingUnionFind()
        result = algorithm.count_islands_stream(_to_generator(matrix))
        assert result == 1


def test_streaming_uf_donut_lake():
    """Tests Donut grid shape"""
    matrix = [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1]
    ]
    algorithm = StreamingUnionFind()
    result = algorithm.count_islands_stream(_to_generator(matrix))
    assert result == 1

