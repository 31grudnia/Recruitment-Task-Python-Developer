import pytest
from unittest.mock import patch

from pathlib import Path

from island_counter.parsers import TextParser
from island_counter.utils import benchmark_time, benchmark_resources


@benchmark_resources
@benchmark_time
def parse_large_file_streaming(parser: TextParser, file_path: Path) -> int:
    """
    Helper function decorated with benchmark tools to stream and
    consume the rows of a very large file.
    """
    row_count = 0

    for _ in parser.stream_rows(file_path):
        row_count += 1
    return row_count


def test_format_tolerance(tmp_path: Path) -> None:
    """
    Scenario: User provides one file with spaces ("1 0 1") and one adjacent ("101").
    Goal: Verify that both formats result in the exact same internal grid data.
    """
    file_spaces = tmp_path / "spaces.txt"
    file_spaces.write_text("1 0 1\n0 1 0\n", encoding="ascii")

    file_no_spaces = tmp_path / "no_spaces.txt"
    file_no_spaces.write_text("101\n010\n", encoding="ascii")

    parser = TextParser()
    grid_spaces = parser.load_all(file_spaces)
    grid_no_spaces = parser.load_all(file_no_spaces)

    # Verify identical internal representations
    assert grid_spaces._data == grid_no_spaces._data


def test_ignore_empty_lines(tmp_path: Path) -> None:
    """
    Scenario: The file has empty lines at the start, middle, and end.
    Goal: Verify that the parser safely ignores them and parses the correct dimensions.
    """
    content = "\n\n1 0 1\n\n0 1 0\n\n"
    file_path = tmp_path / "empty_lines.txt"
    file_path.write_text(content, encoding="ascii")

    parser = TextParser()
    grid = parser.load_all(file_path)

    assert grid.rows == 2
    assert grid.cols == 3
    assert grid._data == [[1, 0, 1], [0, 1, 0]]


def test_ascii_violation(tmp_path: Path) -> None:
    """
    Scenario: Attempting to load a file with non-ASCII characters (UTF-8 binary/emoji).
    Goal: Verify that the parser immediately halts and raises an encoding error.
    """
    content = "101\n01🔥\n"
    file_path = tmp_path / "non_ascii.txt"
    file_path.write_text(content, encoding="utf-8")

    parser = TextParser()
    with pytest.raises(ValueError, match="invalid non-ASCII characters or binary data"):
        parser.load_all(file_path)


def test_inconsistent_row_length(tmp_path: Path) -> None:
    """
    Scenario: First row has 5 columns, second has 4.
    Goal: Verify that the parser detects the geometry mismatch and reports the line number.
    """
    content = "1 0 1 0 1\n1 0 1 0\n"
    file_path = tmp_path / "broken_rectangle.txt"
    file_path.write_text(content, encoding="ascii")

    parser = TextParser()
    with pytest.raises(ValueError, match="Inconsistent row length at line 2"):
        parser.load_all(file_path)


def test_invalid_characters(tmp_path: Path) -> None:
    """
    Scenario: File contains characters other than 0 and 1 (e.g., letters, digit 2).
    Goal: Verify that the parser rejects invalid input.
    """
    parser = TextParser()

    # Case A: Letters
    file_letter = tmp_path / "letter.txt"
    file_letter.write_text("101\n01A\n", encoding="ascii")
    with pytest.raises(ValueError, match="Invalid non-integer character"):
        parser.load_all(file_letter)

    # Case B: Non-binary numbers (e.g., 2)
    file_number = tmp_path / "number.txt"
    file_number.write_text("101\n012\n", encoding="ascii")
    with pytest.raises(ValueError, match="Only 0 and 1 are allowed"):
        parser.load_all(file_number)


def test_streaming_massive_file(tmp_path: Path) -> None:
    """
    Scenario: Streaming a massive file with 5 columns and 1,000,000 rows.
    Goal: Verify that the streaming parser runs in stable, low RAM using benchmarks.
    """
    large_file = tmp_path / "massive_islands.txt"
    row_content = "1 0 1 0 1\n"
    
    chunk = row_content * 100_000
    with open(large_file, "w", encoding="ascii") as f:
        for _ in range(100):
            f.write(chunk)

    # Execute the streaming parser wrapped with benchmark decorators
    parser = TextParser()
    total_rows = parse_large_file_streaming(parser, large_file)

    assert total_rows == 10_000_000
    #  for 1_000_000_000
    # Peak Memory: 58.89 MB
    # User CPU Time: 321.669155s
    # System CPU Time: 3.083867s
    # Coool B)

def test_file_not_found():
    """
    Scenario: File does not exist.
    """
    parser = TextParser()
    with pytest.raises(FileNotFoundError, match="does not exist"):
        parser.load_all(Path("kompletnie_wymyslony_plik.txt"))


def test_permission_error(tmp_path: Path):
    """
    Scenario: File exists, but user has no read permissions (e.g. write-only 000).
    """
    file_path = tmp_path / "locked.txt"
    file_path.write_text("1 0 1", encoding="ascii")
    
    parser = TextParser()
    
    # simulatin non root user, with no permissions 
    with patch("builtins.open", side_effect=PermissionError("Permission denied")):
        with pytest.raises(ValueError, match="Failed to read the file due to an I/O error"):
            parser.load_all(file_path)


def test_directory_instead_of_file(tmp_path: Path):
    """
    Scenario: User accidentally passes a directory path instead of a file.
    """
    dir_path = tmp_path / "fake_file_dir.txt"
    dir_path.mkdir()  
    
    parser = TextParser()
    
    with pytest.raises(ValueError, match="Failed to read the file due to an I/O error"):
        parser.load_all(dir_path)


def test_zero_byte_file(tmp_path: Path):
    """
    Scenario: A purely empty file (0 bytes), created via 'touch'.
    """
    file_path = tmp_path / "zero_bytes.txt"
    file_path.touch()
    
    parser = TextParser()
    with pytest.raises(ValueError, match="empty or contains no valid grid rows"):
        parser.load_all(file_path)


def test_pure_binary_file(tmp_path: Path):
    """
    Scenario: File is a compiled binary / image containing null bytes. 
    """
    file_path = tmp_path / "image.png"
    
    file_path.write_bytes(b"\x00\xFF\x89PNG\r\n\x1a\n")
    
    parser = TextParser()
    with pytest.raises(ValueError, match="contains invalid non-ASCII characters or binary data"):
        parser.load_all(file_path)