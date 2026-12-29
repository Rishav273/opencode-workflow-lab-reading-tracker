# Reading Tracker

A small command-line app for keeping a personal reading list and tracking which books you have read.

## Purpose

This project was built as a learning exercise to develop a greater understanding of the `OpenCode` + `Ponytail` + `Graphify` workflow, 
focused on reducing token usage and applying pragmatic programming principles. 
It intentionally favors a small, simple, standard-library-only implementation over unnecessary abstractions.


## Features

- Add books with a title and author
- List all books with read/unread status
- Mark a book as read
- Search books by title or author
- Show reading statistics (total, read, unread, completion percentage)

## Usage

Run the app as a Python module from the project root:

```bash
python -m reading_tracker add "The Hobbit" "J.R.R. Tolkien"
python -m reading_tracker list
python -m reading_tracker read "The Hobbit"
python -m reading_tracker search "tolkien"
python -m reading_tracker stats
```

Example `stats` output:

```
Total books: 10
Read: 4
Unread: 6
Completion: 40%
```

## Project Structure

```
reading_tracker/
├── __main__.py   # Entry point for `python -m reading_tracker`
├── cli.py        # argparse setup and command output
├── library.py    # Application logic (add, list, read, search, stats)
├── models.py     # Book creation
└── storage.py    # JSON persistence
data/
└── books.json    # Book data
```

## How It Works

- `cli.py` parses commands with `argparse` and delegates to `library.py`.
- `library.py` contains the application logic and reads/writes data via `storage.py`.
- `storage.py` loads and saves a JSON array of book objects at `data/books.json`.
- Each book is stored as `{"title", "author", "read"}`.

Only the Python standard library is used.
