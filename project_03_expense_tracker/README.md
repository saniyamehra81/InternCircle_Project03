# Project 03: Personal Expense Tracker

## Project Description
A menu-driven Python command-line application to record expenses, save them permanently in a CSV file, view all records, filter by category, and calculate category-wise spending totals.

## Features
- Add expenses with date, category, description, and amount.
- View all saved expenses.
- Filter expenses by category.
- Display total spending for each category and a grand total.
- Save data in `expenses.csv`, so records remain available after restarting the program.
- Validate dates (`YYYY-MM-DD`), positive numeric amounts, and required text fields.
- Handle invalid CSV rows without crashing.

## Project Files
- `main.py` — application source code.
- `expenses.csv` — sample expense data containing 12 made-up records.
- `README.md` — project documentation.
- `submission_notes.txt` — submission description, sample output, and problem fixed.

## How to Run
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open the terminal in that folder.
4. Run:

   ```bash
   python main.py
   ```

5. Select an option from the menu.

The program automatically creates `expenses.csv` with a header if the file does not exist. The supplied CSV already contains sample records.

## CSV Format
The CSV file uses these columns:

`date,category,description,amount`

Dates use `YYYY-MM-DD`. Amounts are stored as decimal text in the CSV and converted to `float` for calculations.

## Problem Fixed
The CSV file was initially at risk of creating blank lines between records on Windows. This was fixed by opening CSV files with `newline=""` when reading and writing.

## Concepts Used
- `csv` module (`DictReader` and `DictWriter`)
- File handling with `with`
- Date validation with `datetime`
- Input validation using `while` loops and `try/except`
- Dictionaries and `defaultdict`
- Grouping and summing values
- Sorting category totals

## Requirements
- Python 3.8 or newer
- No external packages required

## Author
Abhi
