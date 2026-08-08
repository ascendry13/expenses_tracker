# Expense Tracker (CLI)

A simple command-line expense tracker built in Python, with data persisted locally in JSON. Built as a hands-on learning project to practice file I/O, functions, and clean separation between logic and interface.

## Status: v1.0

This is an early, actively developed version. Core functionality (adding an expense and saving it) is working. See [Roadmap](#roadmap) below for what's coming next.

## Features (v1.0)

- Add a new expense with amount, category, and a note
- Auto-incrementing expense IDs
- Data persists between runs — saved to `Data.json`
- Handles a missing or corrupted data file gracefully (starts fresh instead of crashing)

## Tech Stack

- Python 3
- Built-in `json` and `os` modules — no external dependencies

## Project Structure

```
expense_tracker/
├── main.py       # entry point — collects user input, drives the program
├── expenses.py   # core logic — load, save, add, delete, totals
├── Data.json     # local data file (auto-created, not tracked in git)
└── .gitignore
```

The project follows a basic separation of concerns:
- **`expenses.py`** contains all the data logic — reading/writing JSON, and functions to add, delete, and summarize expenses. It has no `input()` calls and doesn't know anything about the user interface.
- **`main.py`** handles interaction — prompting the user, calling into `expenses.py`, and displaying results.

## How to Run

```bash
git clone https://github.com/ascendry13/expenses_tracker.git
cd expenses_tracker
py main.py
```

You'll be prompted for an amount, a category, and a note. The expense is saved to `Data.json` in the same folder.

## Data Model

Each expense is stored as a JSON object:

```json
{
    "id": 1,
    "amount": 500,
    "category": "Home",
    "note_text": "Groceries"
}
```

All expenses are stored together as a list in `Data.json`.

## Roadmap

Planned for upcoming versions:

- [ ] Interactive menu loop (add / view / delete / totals in one running session)
- [ ] View all expenses in a readable, formatted list
- [ ] Delete an expense by ID
- [ ] View total spending
- [ ] View spending broken down by category
- [ ] Input validation (reject bad amounts, invalid categories, etc.)
- [ ] Filter expenses by date
- [ ] Edit an existing expense
- [ ] Budget warnings per category
- [ ] CSV export
- [ ] `argparse`-based CLI flags for non-interactive use

## Author

Built by [ascendry13](https://github.com/ascendry13) as a learning project — going from zero to a working Python CLI tool, one version at a time.
