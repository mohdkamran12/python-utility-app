"""Basic calculator helpers."""

from __future__ import annotations

from typing import Callable


class CalculatorError(ValueError):
    """Raised when the calculator receives invalid input."""


Operation = Callable[[float, float], float]


def add(first: float, second: float) -> float:
    return first + second


def subtract(first: float, second: float) -> float:
    return first - second


def multiply(first: float, second: float) -> float:
    return first * second


def divide(first: float, second: float) -> float:
    if second == 0:
        raise CalculatorError("Division by zero is not allowed.")
    return first / second


def calculate(operation: str, first: float, second: float) -> float:
    operations: dict[str, Operation] = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    try:
        return operations[operation](first, second)
    except KeyError as exc:
        raise CalculatorError(f"Unsupported operation: {operation}") from exc
