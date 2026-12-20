import os


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def mean(values):
    if not values:
        raise ValueError("mean of empty list")
    return sum(values) / len(values)
