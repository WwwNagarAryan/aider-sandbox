import os


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b, raising ValueError on zero divisor."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def mean(values):
    """Calculate the arithmetic mean of a list of numbers."""
    if not values:
        raise ValueError("mean of empty list")
    return sum(values) / len(values)
