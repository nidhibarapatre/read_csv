"""
Read Large CSV - Using only Python standard library (no pandas).

Use this if you prefer not to install pandas. Reads one row at a time.
"""

import csv
import os
import sys


def read_csv_row_by_row(file_path: str, max_rows: int = None, process_row=None):
    """
    Read a CSV file row by row. Very memory-efficient.

    Args:
        file_path: Path to the CSV file
        max_rows: Optional limit on rows to read (None = all)
        process_row: Optional function(row_dict, row_number) for each row

    Returns:
        Total number of rows read
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    count = 0
    with open(file_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            count += 1
            if process_row:
                process_row(row, count)
            if max_rows and count >= max_rows:
                break
    return count


def main():
    csv_path = "sample_data.csv"
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]

    max_rows = None
    if len(sys.argv) > 2:
        max_rows = int(sys.argv[2])

    print(f"Reading: {csv_path}" + (f" (max {max_rows} rows)" if max_rows else ""))
    print("-" * 40)

    def show_first_few(row, n):
        if n <= 5:
            print(f"  Row {n}: {row}")

    try:
        total = read_csv_row_by_row(csv_path, max_rows=max_rows, process_row=show_first_few)
        print("-" * 40)
        print(f"Total rows read: {total}")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Run: python generate_sample_csv.py  first to create sample_data.csv")
        sys.exit(1)


if __name__ == "__main__":
    main()
