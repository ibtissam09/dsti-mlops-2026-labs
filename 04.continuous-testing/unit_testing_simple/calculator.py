def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b

def success_rate(successful, total):
    if total == 0:
        raise ValueError("Total must be greater than zero")

    return successful / total * 100