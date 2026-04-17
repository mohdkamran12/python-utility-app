# Python Utility App

A modular command-line utility application built with Python.

## Features

- Calculator for basic arithmetic
- File organizer by extension
- Password generator
- Menu-driven interface
- Input validation and exception handling

## Requirements

- Python 3.10 or newer

## Run

```bash
python main.py
```

## Project Structure

- `main.py`: application entry point
- `utility_app/calculator.py`: arithmetic helpers
- `utility_app/file_organizer.py`: file sorting logic
- `utility_app/password_generator.py`: password generation helpers
- `utility_app/menu.py`: interactive CLI

## Notes for a future GUI

This project is structured so the core logic stays separate from the interface. That makes it straightforward to add a Tkinter front end later by reusing the same calculator, file organizer, and password generator functions.
