# Reading Large CSV Files with Python

This project shows how to read **large CSV files** without loading the whole file into memory, so your program stays fast and doesn’t run out of RAM.

---

## What’s in this project

| File | Purpose |
|------|--------|
| `requirements.txt` | Python dependencies (pandas) |
| `generate_sample_csv.py` | Creates a sample large CSV for testing |
| `read_large_csv.py` | Reads CSV in **chunks** using pandas (recommended) |
| `read_large_csv_stdlib.py` | Reads CSV **row by row** using only the standard library (no pandas) |
| `README.md` | This file – setup and usage |

---

## Step-by-step explanation

### 1. Why not load the whole file?

- **Small CSV**: `pd.read_csv("file.csv")` loads everything into memory. Fine for small files.
- **Large CSV**: Same call can use gigabytes of RAM and slow down or crash.

**Solution:** Process the file in **chunks** (e.g. 10,000 rows at a time) or **row by row**, so only a small part is in memory at once.

### 2. Chunked reading (pandas) – `read_large_csv.py`

- `pd.read_csv(..., chunksize=10000)` returns an **iterator** of DataFrames.
- Each iteration gives you one “chunk” (e.g. 10,000 rows).
- You process that chunk (filter, aggregate, write to DB, etc.) and then move to the next.
- Memory usage stays roughly constant no matter how big the file is.

### 3. Row-by-row reading (standard library) – `read_large_csv_stdlib.py`

- Uses only the built-in `csv` module (no pandas).
- `csv.DictReader` reads one row at a time and yields a dictionary.
- Best when you need minimal memory and don’t need pandas operations.

### 4. Generating a sample CSV – `generate_sample_csv.py`

- Creates a CSV with columns: `id`, `name`, `email`, `amount`, `date`, `category`.
- You can choose how many rows to generate (default 50,000) to simulate a “large” file.

---

## How to run (step by step)

### Step 1: Open a terminal in the project folder

```bash
cd c:\Users\HP\OneDrive\Desktop\large_csv
```

### Step 2: Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it:

- **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Windows (Command Prompt):**
  ```cmd
  venv\Scripts\activate.bat
  ```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

This installs `pandas` (needed only for `read_large_csv.py`).

### Step 4: Generate a sample large CSV

```bash
python generate_sample_csv.py
```

This creates `sample_data.csv` with 50,000 rows.

To create a different number of rows (e.g. 100,000):

```bash
python generate_sample_csv.py 100000
```

### Step 5: Read the large CSV

**Option A – Chunked reading (pandas):**

```bash
python read_large_csv.py
```

- Uses default file: `sample_data.csv`
- Default chunk size: 10,000 rows

Custom file and chunk size:

```bash
python read_large_csv.py path\to\your\file.csv 20000
```

**Option B – Row-by-row (no pandas):**

```bash
python read_large_csv_stdlib.py
```

Optional: limit to first N rows (e.g. 1000):

```bash
python read_large_csv_stdlib.py sample_data.csv 1000
```

---

## Quick reference

| Goal | Command |
|------|--------|
| Create 50k-row sample CSV | `python generate_sample_csv.py` |
| Create 100k-row sample CSV | `python generate_sample_csv.py 100000` |
| Read with pandas (chunks) | `python read_large_csv.py` |
| Read with pandas, custom file & chunk size | `python read_large_csv.py myfile.csv 20000` |
| Read with standard library only | `python read_large_csv_stdlib.py` |
| Read with standard library, limit rows | `python read_large_csv_stdlib.py sample_data.csv 1000` |

---

## Using your own CSV file

1. Put your CSV in the project folder (or use its full path).
2. Run:
   - **Pandas:**  
     `python read_large_csv.py your_file.csv 10000`
   - **Standard library:**  
     `python read_large_csv_stdlib.py your_file.csv`

You can change the scripts to add your own logic (e.g. filtering, writing to a database, or computing statistics) inside the chunk or row processing functions.
