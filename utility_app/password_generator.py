"""Password generation helpers."""

from __future__ import annotations

import random
import string


class PasswordError(ValueError):
    """Raised when password settings are invalid."""


def generate_password(length: int, use_symbols: bool = True) -> str:
    if length < 4:
        raise PasswordError("Password length must be at least 4 characters.")

    pool = string.ascii_letters + string.digits
    if use_symbols:
        pool += string.punctuation

    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
    ]

    if use_symbols:
        password.append(random.choice(string.punctuation))

    while len(password) < length:
        password.append(random.choice(pool))

    random.shuffle(password)
    return "".join(password[:length])
