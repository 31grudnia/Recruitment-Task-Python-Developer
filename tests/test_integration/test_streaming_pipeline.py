from pathlib import Path
from island_counter.parsers.txt_file_parser import TextParser
from island_counter.algorithms.streaming_union_find import StreamingUnionFind
from island_counter.utils.benchmark import benchmark_time, benchmark_resources


@benchmark_resources
@benchmark_time
def run_streaming_integration(
    parser: TextParser, 
    algorithm: StreamingUnionFind, 
    file_path: Path
) -> int:
    row_generator = parser.stream_rows(file_path)
    return algorithm.count_islands_stream(row_generator)


def test_integration_massive_file_streaming(tmp_path: Path) -> None:
    """
    Integration Test: Combines TextParser and StreamingUnionFind )
    to process a 10,000,000-row file in a memory-stable way.
    
    Expected result: Exactly 3 continuous vertical bars of land (3 islands).
    """
    large_file = tmp_path / "integration_massive_islands.txt"
    row_content = "1 0 1 0 1\n"
    
    chunk = row_content * 100_000
    with open(large_file, "w", encoding="ascii") as f:
        for _ in range(100):
            f.write(chunk)

    parser = TextParser()
    algorithm = StreamingUnionFind()

    total_islands = run_streaming_integration(parser, algorithm, large_file)

    assert total_islands == 3