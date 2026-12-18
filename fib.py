"""Infinite Fibonacci sequence with a generator."""
from itertools import islice, takewhile


def fib():
    """Yield Fibonacci numbers forever: 0, 1, 1, 2, 3, 5, ..."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def fib_up_to(limit):
    """Return the Fibonacci numbers that are not greater than `limit`."""
    return list(takewhile(lambda n: n <= limit, fib()))


if __name__ == "__main__":
    print(fib_up_to(100))
    print(list(islice(fib(), 10)))  # first ten numbers
