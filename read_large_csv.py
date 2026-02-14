"""
Read Large CSV File - Memory-Efficient Approach

This script demonstrates how to read a large CSV file without loading
the entire file into memory at once. It uses chunked reading.
"""

import pandas as pd
import os
import sys


def read_csv_in_chunks(file_path: str, chunk_size: int = 10000, process_chunk=None):
    """
    Read a large CSV file in chunks to avoid running out of memory.

    Args:
        file_path: Path to the CSV file
        chunk_size: Number of rows to read at a time (default: 10,000)
        process_chunk: Optional function to process each chunk (receives DataFrame)

    Returns:
        Total number of rows read
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    total_rows = 0
    chunk_number = 0

    # chunksize= makes read_csv return an iterator of DataFrames
    for chunk in pd.read_csv(file_path, chunksize=chunk_size):
        chunk_number += 1
        total_rows += len(chunk)

        if process_chunk:
            process_chunk(chunk, chunk_number)

    return total_rows


def main():
    # Default: use sample_data.csv in the same folder
    csv_path = "sample_data.csv"
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]

    chunk_size = 10000
    if len(sys.argv) > 2:
        chunk_size = int(sys.argv[2])

    print(f"Reading: {csv_path}")
    print(f"Chunk size: {chunk_size} rows")
    print("-" * 40)

    def print_chunk_info(chunk, chunk_num):
        """Example: print summary for each chunk."""
        print(f"  Chunk {chunk_num}: {len(chunk)} rows, columns: {list(chunk.columns)}")

    try:
        total = read_csv_in_chunks(csv_path, chunk_size=chunk_size, process_chunk=print_chunk_info)
        print("-" * 40)
        print(f"Total rows read: {total}")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Run: python generate_sample_csv.py  first to create sample_data.csv")
        sys.exit(1)


if __name__ == "__main__":
    main()
