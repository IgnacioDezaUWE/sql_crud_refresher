# SQL CRUD Refresher | Ignacio Deza

A Jupyter notebook tutorial covering SQL CRUD operations, JOINs,
aggregations, and window functions. Uses [DuckDB](https://duckdb.org) and the
[Chinook dataset](https://github.com/lerocha/chinook-database) (a digital music
store generally used for testing DBs).

---

## Requirements

- Python 3.10 or higher — [download Conda Here](https://www.anaconda.com/docs/getting-started/miniconda/install/overview)
- The setup script downloads the Chinook database on first run

That is all. Everything else is handled automatically.

- In case you don't have these requirements, you can still run the ```sql_crud_refresher.ipynb``` notebook in [Google Colab](http://colab.research.google.com/), just go to that website, "upload" the notebook and it is good to go.

---

## Getting started

### Step 1 — Download the tutorial

**Option A — Git (recommended):**
```bash
git clone https://github.com/IgnacioDezaUWE/sql_crud_refresher.git
cd sql_crud_refresher
```

**Option B — Download ZIP:**
Click the green **Code** button on GitHub → **Download ZIP**, then unzip and open
a terminal in the resulting folder.

---

### Step 2 — Run the setup script

The setup script creates an isolated Python environment, installs all
dependencies, and opens the notebook in your browser.

**macOS / Linux:**
```bash
python3 setup.py
```

**Windows:**
```
python setup.py
```

> On Windows, open **Command Prompt** or **PowerShell**, navigate to the folder
> with `cd`, and run the command above.
> The first run takes 1–2 minutes while packages download. Subsequent runs are instant.

---

### Step 3 — Work through the notebook

Jupyter will open in your browser automatically. Open `sql_crud_refresher.ipynb`
if it does not open on its own.

Run the **Setup** cell first (Section 0) — it downloads the Chinook database.
Then work through each section in order.

---

## Starting fresh

If something goes wrong with the environment:

```bash
python3 setup.py --clean   # removes .venv
python3 setup.py           # rebuilds from scratch
```

---

## What is in the notebook?

| Section | Topic |
|---|---|
| 0 | Setup — downloads Chinook, connects DuckDB |
| 1 | READ — SELECT, WHERE, LIKE, DISTINCT, computed columns |
| 2 | CREATE — INSERT, CREATE TABLE AS SELECT |
| 3 | UPDATE — single row and bulk conditional updates |
| 4 | DELETE — targeted and complement patterns |
| 5 | JOINs — INNER JOIN, LEFT JOIN, unmatched rows |
| 6 | Aggregations — GROUP BY, HAVING, COUNT, SUM, AVG |
| 7 ✦ | Window functions  — RANK, running totals, LAG, top-N per group |

Each section includes a worked example, a practice exercise, and a note showing
the pandas equivalent.

---

## Dataset

**Chinook** is a sample database modelling a digital music store.
Created by [Luis Rocha](https://github.com/lerocha/chinook-database), used widely
for SQL teaching. 



---

## Troubleshooting

**`python3: command not found` (macOS/Linux)**
Try `python` instead of `python3`. If neither works, Python is not installed.

**`python is not recognized` (Windows)**
Python is not on your PATH. Re-run the Python installer, and on the first screen
tick **"Add Python to PATH"** before clicking Install.

**Jupyter does not open in the browser**
Copy the URL shown in the terminal (starts with `http://127.0.0.1:8888/...`) and
paste it into your browser manually.

**The Setup cell in the notebook fails with a network error**
Check your internet connection. The notebook downloads ~1 MB from GitHub on first
run.

--

## Version 1.0.1
Fixed issue where windows didn't understand the tmp folder. **Thanks Karan for the patch**