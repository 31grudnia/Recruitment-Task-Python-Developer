import sys
import argparse
from pathlib import Path

from island_counter.parsers.txt_file_parser import TextParser
from island_counter.algorithms.streaming_union_find import StreamingUnionFind
from island_counter.utils import benchmark as bm


@bm.benchmark_resources
@bm.benchmark_time 
def run_island_counter(file_path: Path) -> int:
    parser = TextParser()
    row_generator = parser.stream_rows(file_path)

    algorithm = StreamingUnionFind()
    return algorithm.count_islands_stream(row_generator)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Stream a 2D binary grid from a text file and count the islands."
    )
    parser.add_argument(
        "filepath",
        type=str,
        help="Path to the plain text file containing the binary grid."
    )
    parser.add_argument(
        "--benchmark",
        action="store_true",
        help="Enable performance benchmark outputs printed to STDERR."
    )

    args = parser.parse_args()
    file_path = Path(args.filepath)

    if args.benchmark:
        bm.show_benchmarks = True

    try:
        island_count = run_island_counter(file_path)
        print(island_count)
    except FileNotFoundError as e:
        print(f"[Error] File not found: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"[Error] Validation error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"[Unexpected Error] {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()