"""
Generate a sample large CSV file for testing.

Creates a CSV with configurable number of rows. Default: 50,000 rows.
"""

import csv
import random
import sys
from datetime import datetime, timedelta


def generate_sample_csv(output_path: str = "sample_data.csv", num_rows: int = 50000):
    """
    Create a sample CSV file with random data.

    Args:
        output_path: Where to save the CSV
        num_rows: Number of data rows (excluding header)
    """
    headers = ["id", "name", "email", "amount", "date", "category"]

    categories = ["Electronics", "Clothing", "Food", "Books", "Sports", "Home"]
    names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry"]

    start_date = datetime(2020, 1, 1)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)

        for i in range(1, num_rows + 1):
            name = random.choice(names)
            email = f"{name.lower()}{i}@example.com"
            amount = round(random.uniform(10.0, 500.0), 2)
            days = random.randint(0, 1000)
            date = (start_date + timedelta(days=days)).strftime("%Y-%m-%d")
            category = random.choice(categories)
            writer.writerow([i, name, email, amount, date, category])

    print(f"Created {output_path} with {num_rows} rows.")


if __name__ == "__main__":
    rows = 50000
    if len(sys.argv) > 1:
        rows = int(sys.argv[1])
    generate_sample_csv("sample_data.csv", num_rows=rows)
