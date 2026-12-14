# Expense Data Cleaning and Exploratory Data Analysis

## Project overview
A beginner-friendly Python project that cleans a fictional expense dataset and performs exploratory data analysis using Pandas, NumPy and Matplotlib.

## Project files
- `expenses.csv` — original dataset (17 records, including missing values and one duplicate).
- `expense_analysis.py` — data cleaning, analysis, output generation and chart creation.
- `clean.csv` — generated cleaned dataset.
- `category_totals.csv` — generated category-wise totals.
- `category_expenses.png` — generated labelled bar chart.
- `testing_evidence.txt` — test cases and recorded results.
- `requirements.txt` — Python dependencies.

## Requirements
- Python 3.9 or newer
- Packages listed in `requirements.txt`

## How to run
Open a terminal in this folder and run:

```bash
pip install -r requirements.txt
python expense_analysis.py
```

The program reads `expenses.csv` and creates `clean.csv`, `category_totals.csv` and `category_expenses.png` in the same folder.

## Cleaning steps
1. Load the CSV dataset.
2. Report missing values and exact duplicate rows.
3. Remove exact duplicate rows.
4. Fill missing categories with `Unknown`.
5. Fill missing descriptions with `Not Specified`.
6. Convert expense amounts to numeric values and replace missing amounts with the median of available amounts (calculated with NumPy).
7. Convert dates to datetime values and remove rows with invalid dates.

## Analysis
The program calculates category-wise expense totals, overall total, average, maximum and minimum expenses. It also saves a labelled bar chart.

## Observations
- The supplied dataset has 17 rows before cleaning.
- It contains one exact duplicate row.
- Missing category, description and amount values are deliberately included.
- After removing the duplicate and filling missing values, 16 records remain.
- The `Unknown` category is retained as a separate category in the analysis.

## Limitations
- The dataset is fictional and small; it does not represent real spending patterns.
- Median imputation is a simple choice and may not be appropriate for every financial dataset.
- Only exact duplicate rows are removed; similar expenses with different descriptions are not treated as duplicates.
- Rows with invalid dates are removed rather than inferred.
- The program expects the input file to be named `expenses.csv`.

## Academic integrity
Review the code, run it yourself, inspect the generated outputs and adapt the work according to your study sheet and instructor's acceptance criteria.
