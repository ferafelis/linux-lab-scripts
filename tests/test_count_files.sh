#!/bin/bash

set -e

TEST_DIR=$(mktemp -d)
trap 'rm -rf "$TEST_DIR"' EXIT

# Test 1
touch "$TEST_DIR/file1.txt"
touch "$TEST_DIR/file2.txt"
touch "$TEST_DIR/file3.pdf"

OUTPUT=$(printf 'txt\n' | bash ./count_files.sh "$TEST_DIR")

if [[ "$OUTPUT" == *"Файли з розширенням .txt (включно з піддиректоріями): 2"* ]]; then
    echo "PASS: File counting"
else
    echo "FAIL: File counting"
    exit 1
fi

# Test 2
if printf 'txt\n' | bash ./count_files.sh "$TEST_DIR/nonexistent" > /dev/null 2>&1; then
    echo "FAIL: Invalid directory"
    exit 1
else
    echo "PASS: Invalid directory handling"
fi
