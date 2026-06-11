#!/usr/bin/env bash

# Exit immediately if a command exits with a non-zero status
set -e

IMAGE_NAME="island-counter"
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" &> /dev/null && pwd)
BENCHMARK_FLAG=""
HELP_FLAG=""
TESTS_FLAG=""
INPUT_FILE=""

# Parse arguments to detect --benchmark, --help, or --tests anywhere in the command line
for arg in "$@"; do
    if [ "$arg" == "--benchmark" ]; then
        BENCHMARK_FLAG="--benchmark"
    elif [ "$arg" == "--help" ] || [ "$arg" == "-h" ]; then
        HELP_FLAG="--help"
    elif [ "$arg" == "--tests" ] || [ "$arg" == "-t" ]; then
        TESTS_FLAG="--tests"
    else
        INPUT_FILE="$arg"
    fi
done

# If help is requested, bypass file checks and run help directly in Docker
if [ -n "$HELP_FLAG" ]; then
    if [[ "$(docker images -q $IMAGE_NAME 2> /dev/null)" == "" ]]; then
        echo "Docker image '$IMAGE_NAME' not found. Building..."
        docker build -t $IMAGE_NAME .
    fi
    docker run --rm $IMAGE_NAME python -m island_counter --help
    exit 0
fi

# 3. If tests are requested, run pytest inside Docker with live volume mounts
if [ -n "$TESTS_FLAG" ]; then
    if [[ "$(docker images -q $IMAGE_NAME 2> /dev/null)" == "" ]]; then
        echo "Docker image '$IMAGE_NAME' not found. Building..."
        docker build -t $IMAGE_NAME .
    fi
    echo "Running the test suite inside Docker..."
    docker run --rm \
        -v "$SCRIPT_DIR/src:/counting_islands/src" \
        -v "$SCRIPT_DIR/tests:/counting_islands/tests" \
        $IMAGE_NAME \
        pytest -v -s
    exit 0
fi

# 4. Validation: Check if a file path argument was provided
if [ -z "$INPUT_FILE" ]; then
    echo "Usage: $0 <path_to_text_file> [--benchmark]"
    echo "For help: $0 --help"
    echo "To run tests: $0 --tests"
    exit 1
fi

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "Error: Docker is not installed or not in PATH." >&2
    exit 1
fi

# Verify if file exists on the host machine before proceeding
if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: File '$INPUT_FILE' does not exist." >&2
    exit 1
fi

# Resolve absolute path, directory path, and base filename
ABS_FILE_PATH=$(realpath "$INPUT_FILE")
DIR_PATH=$(dirname "$ABS_FILE_PATH")
FILE_NAME=$(basename "$ABS_FILE_PATH")

# Check if the Docker image is built. If not, build it automatically.
if [[ "$(docker images -q $IMAGE_NAME 2> /dev/null)" == "" ]]; then
    echo "Docker image '$IMAGE_NAME' not found. Building..."
    docker build -t $IMAGE_NAME .
fi

docker run --rm \
    -v "$SCRIPT_DIR/src:/counting_islands/src" \
    -v "$DIR_PATH:/data:ro" \
    $IMAGE_NAME \
    python -m island_counter /data/"$FILE_NAME" $BENCHMARK_FLAG