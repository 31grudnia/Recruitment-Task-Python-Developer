# Island Counter 🫪 

A memory-efficient Python command-line application that counts the number of islands (connected components of `1`s) in a 2D binary grid provided via a text file. 

## 🚀 Features
* **O(cols) Memory Complexity:** Uses a Single-Pass Streaming Union-Find algorithm with Active Label Garbage Collection. Safely processes massive files (e.g., 10,000,000+ rows) using less than ~50MB of RAM. No `StackOverflow` or `OutOfMemory` exceptions.
* **8-Way Connectivity:** Islands are connected both orthogonally and diagonally by default.
* **Defensive Programming:** On-the-fly validation for non-ASCII characters, inconsistent row lengths, empty files, and invalid integers.
* **Fully Dockerized:** Zero local Python dependencies required. Runs in an isolated `python:3.14-slim` container.
* **Clean STDOUT:** Complies strictly with task requirements. Outputs **only** the final integer to `STDOUT`. All errors and diagnostics are safely routed to `STDERR`.

## 🛠️ Prerequisites
* **Docker** installed and running.

## 💻 Usage

Make sure the run script is executable before the first run:
```bash
chmod +x run.sh
```

### 1. Basic Execution (Task Default)
Counts islands and prints **only** the result to `STDOUT`.
```bash
./run.sh path/to/your/file.txt
```

### 2. Help Menu
Displays expected parameters (fulfills the requirement of describing parameters when run without them).
```bash
./run.sh --help
```

### 3. Diagnostic / Benchmark Mode
Prints the island count to `STDOUT` and detailed execution metrics (Peak RAM usage, CPU time) to `STDERR`.
```bash
./run.sh path/to/your/file.txt --benchmark
```

## 🧪 Testing
The solution is fully covered by unit and integration tests using `pytest` (including extreme edge cases, I/O errors, and 100MB+ file integration tests). 

To run the test suite inside the Docker container:
```bash
./run.sh --tests
```

## 🏗️ Architecture & Implementation Strategy
Given the technical restriction that the input file *could be very large*, standard recursive algorithms (DFS/BFS) were rejected due to the risk of `RecursionError` and excessive RAM consumption.

**Solution:**
1. **Lazy File Parsing:** The `TextParser` acts as a Python Generator (`yield`), reading the file line-by-line without loading the entire matrix into memory.
2. **Streaming Union-Find (DSU):** Operates via a sliding window. It connects land cells dynamically and immediately destroys disjoint sets of islands that are no longer active in the current row. 

## 🔮 Future Improvements
If more time were allocated, the following features would be implemented:
1. **CI/CD & Code Quality Pipeline:** Integration with GitHub Actions to automatically run `pytest`, `Ruff` (linter/formatter), and `mypy` (static type checking) on every commit.
2. **Customizable Grid Symbols:** Allowing users to define custom characters for water and land (e.g., `--land # --water .`) via CLI arguments.
3. **Advanced Logging:** Replacing STDERR prints with the standard Python `logging` module for better log rotation and file output.
4. **Hoshen-Kopelman Algorithm:** Adding a Two-Pass Hoshen-Kopelman strategy to not only count but also label and visually export (e.g., to an image or PDF) colored components of the islands for smaller in-memory grids.

# 🫪 🫪 🫪 