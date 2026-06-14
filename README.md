# SkillCraft Technology — Task 02: Data Cleaning & Preparation (Python + Pandas)

This project loads a **Global Superstore**-like CSV, cleans it (missing values, duplicates, column names, dates, numeric types, and whitespace cleanup), and saves the cleaned output.

## Folder Structure
```text
skillcraft-task02/
  main.py
  requirements.txt
  README.md
  data/
    raw/
      global_superstore.csv
    processed/
      cleaned_global_superstore.csv
```

> Note: `data/processed/cleaned_global_superstore.csv` will be generated when you run the project.

## What the script does
- Loads: `data/raw/global_superstore.csv`
- Cleaning steps:
  - Missing values handling
  - Remove duplicate rows
  - Fix column names (trim + lowercase + underscores)
  - Convert date columns to `datetime`
  - Convert numeric columns correctly (coerce invalid values)
  - Remove unwanted spaces in text columns (trim)
- Saves to: `data/processed/cleaned_global_superstore.csv`

## Run Instructions (VS Code terminal)
From the project root (the folder containing `main.py`):

### 1) Create a virtual environment (recommended)
```bash
python -m venv .venv
```

### 2) Activate it
**Windows (PowerShell):**
```bash
.\.venv\Scripts\Activate.ps1
```

**Windows (cmd.exe):**
```bash
.\.venv\Scripts\activate.bat
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

### 4) Run the cleaning job
```bash
python main.py
```

## Expected Terminal Output
You should see messages like:
- ✅ Dataset loaded successfully
- 📌 Original Shape: rows, columns
- ✅ Missing values handled
- ✅ Duplicate rows removed
- ✅ Date columns converted
- ✅ Data types fixed
- ✅ Cleaned dataset saved successfully
- 📁 Output file: data/processed/cleaned_global_superstore.csv

