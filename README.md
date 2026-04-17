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

## Quick Start

### 1. Clone and enter the project

```bash
git clone <your-repo-url>
cd python-utility-app
```

### 2. Create a virtual environment (recommended)

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

This project currently uses only the Python standard library, so there are no required third-party packages to install.

### 4. Run the app

```bash
python main.py
```

## How to Use

When you run the app, you will see a menu:

1. Calculator
2. File Organizer
3. Password Generator
4. Exit

### Calculator Example

- Enter first number: `10`
- Choose operation: `*`
- Enter second number: `2`
- Result: `20.0`

Division by zero and invalid operators are handled with clear error messages.

### File Organizer Example

Suppose a folder contains:

- `report.pdf`
- `photo.jpg`
- `notes.txt`

After organizing, files are moved into extension folders:

- `pdf/report.pdf`
- `jpg/photo.jpg`
- `txt/notes.txt`

Files with no extension go into `no_extension/`.

### Password Generator Example

- Enter length: `12`
- Include symbols? `y` or `n`

Rules enforced by the app:

- Minimum length is 4.
- Password includes at least one lowercase letter, one uppercase letter, and one digit.
- If symbols are enabled, at least one symbol is included.

## Project Structure

- `main.py`: application entry point
- `utility_app/calculator.py`: arithmetic helpers
- `utility_app/file_organizer.py`: file sorting logic
- `utility_app/password_generator.py`: password generation helpers
- `utility_app/menu.py`: interactive CLI

## Running Tests

This project uses Python's built-in `unittest` framework.

Run all tests:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Run a single test file:

```bash
python -m unittest tests/test_calculator.py
```

Test files are located in `tests/`.

## File Organizer Safety Notes

- The organizer moves files (it does not copy them).
- It only organizes files directly inside the folder you provide.
- Existing subfolders are left as-is.
- If a filename already exists in a target extension folder, a suffix such as `_1`, `_2`, etc. is added automatically.

## Troubleshooting

### Python command not found

- Try `python3 main.py` on macOS/Linux.
- Confirm Python 3.10+ is installed and on your PATH.

### Permission errors while organizing files

- Make sure you have write access to the selected folder.
- Close applications that might be locking files.

### Nothing moved by File Organizer

- Ensure the selected path is a valid directory.
- Only files at the top level of that directory are moved.

## Contributing

1. Fork the repo and create a feature branch.
2. Make your changes.
3. Run tests locally.
4. Open a pull request with a clear summary.

## Roadmap

- Add a Tkinter GUI that reuses the current core modules.
- Add more calculator operations and better history display.
- Add optional secure clipboard support for generated passwords.

## Notes for a future GUI

This project is structured so the core logic stays separate from the interface. That makes it straightforward to add a Tkinter front end later by reusing the same calculator, file organizer, and password generator functions.
