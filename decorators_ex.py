"""Function decorators.

A decorator wraps a function in another function. It keeps cross-cutting
concerns such as timing, logging or retries out of the main logic and
removes duplicated boilerplate.
"""
import functools
import time


def time_it(func):
    """Print how long the wrapped function took, in milliseconds."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"{func.__name__} took {elapsed_ms:.2f} ms")
        return result

    return wrapper


def retry(times=3, exceptions=(Exception,)):
    """Retry the wrapped function up to `times` attempts on the given exceptions."""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
        return wrapper

    return decorator


@time_it
def cal_sqr(numbers):
    return [n * n for n in numbers]


@time_it
def cal_cube(numbers):
    return [n * n * n for n in numbers]


if __name__ == "__main__":
    cal_sqr(range(1, 100_000))
    cal_cube(range(1, 100_000))
