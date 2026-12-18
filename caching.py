"""Memoisation with functools.lru_cache and a hand-written decorator."""
from functools import lru_cache, wraps
from typing import Callable


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Fibonacci in linear time thanks to caching."""
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def memoize(func: Callable) -> Callable:
    """A minimal version of lru_cache for hashable positional arguments."""
    cache: dict = {}

    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache  # type: ignore[attr-defined]
    return wrapper


@memoize
def grid_paths(rows: int, cols: int) -> int:
    """Number of right/down paths through a grid."""
    if rows == 1 or cols == 1:
        return 1
    return grid_paths(rows - 1, cols) + grid_paths(rows, cols - 1)


if __name__ == "__main__":
    print(fib(80))
    print(grid_paths(10, 10))
    print(fib.cache_info())
