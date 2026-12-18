"""Context managers: class-based and with contextlib.

Both guarantee cleanup code runs even when the block raises.
"""
from contextlib import contextmanager
import time


class Timer:
    """Measure how long a block takes."""

    def __enter__(self) -> "Timer":
        self.start = time.perf_counter()
        self.elapsed = 0.0
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.elapsed = time.perf_counter() - self.start
        return False  # never swallow exceptions


@contextmanager
def managed_resource(name: str, log: list[str]):
    """Open and always close a resource, recording each step."""
    log.append(f"open {name}")
    try:
        yield name
    finally:
        log.append(f"close {name}")


if __name__ == "__main__":
    with Timer() as t:
        sum(range(1_000_000))
    print(f"took {t.elapsed:.4f}s")

    steps: list[str] = []
    try:
        with managed_resource("db-connection", steps):
            raise RuntimeError("query failed")
    except RuntimeError:
        pass
    print(steps)
