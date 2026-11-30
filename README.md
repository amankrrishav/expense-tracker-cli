# Expense Tracker CLI

A small command-line tool to log expenses, list them, and see totals by category. Built in Python with `argparse`. Data is saved to a local JSON file, so it persists between runs.

## Requirements
- Python 3.8+
- No external packages (standard library only)

## Usage
```bash
# Add an expense
python3 tracker.py add --amount 250 --category food

# List all expenses
python3 tracker.py list

# Show total spent and the breakdown by category
python3 tracker.py total
```

## Example
```
$ python3 tracker.py add --amount 250 --category food
Added.
$ python3 tracker.py add --amount 100 --category travel
Added.
$ python3 tracker.py list
You spent 250.0 on food.
You spent 100.0 on travel.
$ python3 tracker.py total
Total: 350.0
{'food': 250.0, 'travel': 100.0}
```

## How it works

- `Expense` holds one expense (amount and category). Categories are lowercased, so `Food` and `food` count as the same.
- `ExpenseTracker` manages the list and provides `add`, `total`, `list_all`, `by_category`, `save` and `load_back`.
- Expenses are stored in `expenses.json` in the folder you run the command from. A missing or corrupted file starts you with an empty list.
- `argparse` subparsers map each command word (`add`, `list`, `total`) to a tracker method.

## Project structure
```
tracker.py       # classes + CLI
expenses.json    # created automatically on first add
```

## What I learned

First CLI I built: classes, JSON persistence, error handling, and `argparse` subparsers.