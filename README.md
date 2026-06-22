# Library Management System

A command-line library management application built with Python and SQLite.

## Features

- Add, list, update, and delete books
- Add, list, and delete members
- Borrow and return books
- List all borrowing records

## Technologies

- Python 3
- SQLite3
- pytest

## Project Structure
library-management/

├── database.py          # Database connection and initialization

├── library.py           # Core CRUD operations

├── main.py              # CLI interface

├── README.md

└── tests/

└── test_library.py  # Unit tests

## Setup and Run

1. Clone the repository:
git clone https://github.com/kkorkmaz00/library-management.git

cd library-management

2. Run the application:
python main.py

3. Run tests:
python -m pytest tests/test_library.py -v

## Database Schema

- **books** — id, title, author, year, available
- **members** — id, name, email
- **borrowings** — id, book_id, member_id, borrow_date, return_date