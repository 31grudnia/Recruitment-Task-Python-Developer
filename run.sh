#!/usr/bin/env bash

# Exit immediately if a command exits with a non-zero status
set -e

IMAGE_NAME="island-counter"

# Validation: Check if file path argument is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <path_to_text_file>"
    exit 1
fi

INPUT_FILE="$1"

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

# Run the CLI in Docker, mounting the file's directory as a read-only volume
docker run --rm \
    -v "$DIR_PATH:/data:ro" \
    $IMAGE_NAME \
    python -m island_counter /data/"$FILE_NAME"