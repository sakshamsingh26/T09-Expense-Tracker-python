# Personal Expense Tracker

A very basic command-line expense tracker written in Python for a college lab assignment :)
It uses standard Python without any external dependencies and keeps everything saved in a local CSV file.

## What it does
- Add expense entries (date, category, amount, description, payment method)
- View all logged transactions in a table with the total sum
- Generate monthly summaries with a category breakdown
- Delete transactions by ID

## Requirements
- Python 3 (built-in modules only: `csv`, `os`, `datetime`)

## How to Run

Clone the repository and run:

```bash
python main.py
```

If `expenses.csv` isn't present, the script generates it automatically on first run.
