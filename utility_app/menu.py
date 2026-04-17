"""Interactive command-line interface for the utility app."""

from __future__ import annotations

import os
from datetime import datetime

from .calculator import CalculatorError, calculate
from .file_organizer import FileOrganizerError, organize_files
from .password_generator import PasswordError, generate_password


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    input("\nPress Enter to continue...")


def read_int(prompt: str, minimum: int | None = None, maximum: int | None = None) -> int:
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if minimum is not None and value < minimum:
            print(f"Value must be at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"Value must be at most {maximum}.")
            continue
        return value


def read_float(prompt: str) -> float:
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a valid number.")


def calculator_flow() -> None:
    print("\nCalculator")
    first = read_float("Enter first number: ")
    operation = input("Choose operation (+, -, *, /): ").strip()
    second = read_float("Enter second number: ")

    try:
        result = calculate(operation, first, second)
        print(f"Result: {result}")
    except CalculatorError as error:
        print(f"Calculator error: {error}")


def password_flow() -> None:
    print("\nPassword Generator")
    length = read_int("Enter password length (minimum 4): ", minimum=4)
    symbols_answer = input("Include symbols? (y/n): ").strip().lower()
    use_symbols = symbols_answer != "n"

    try:
        password = generate_password(length, use_symbols=use_symbols)
        print(f"Generated password: {password}")
    except PasswordError as error:
        print(f"Password error: {error}")


def file_organizer_flow() -> None:
    print("\nFile Organizer")
    directory = input("Enter a folder path to organize: ").strip()

    try:
        summary = organize_files(directory)
        print(f"Moved {summary['moved_count']} file(s) in {summary['directory']}")
        for extension, filenames in summary["groups"].items():
            print(f"  {extension}: {', '.join(filenames)}")
        print(f"Completed at {summary['timestamp']}")
    except FileOrganizerError as error:
        print(f"File organizer error: {error}")
    except OSError as error:
        print(f"System error while moving files: {error}")


def show_menu() -> None:
    while True:
        clear_screen()
        print("Python Utility App")
        print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print()
        print("1. Calculator")
        print("2. File Organizer")
        print("3. Password Generator")
        print("4. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            calculator_flow()
            pause()
        elif choice == "2":
            file_organizer_flow()
            pause()
        elif choice == "3":
            password_flow()
            pause()
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid selection. Try again.")
            pause()
