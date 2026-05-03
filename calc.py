def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        raise ValueError("div by zero")
    return a / b


def power(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result
