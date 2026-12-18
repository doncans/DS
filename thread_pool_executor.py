"""Thread and process pools with concurrent.futures.

Threads suit I/O-bound work such as HTTP calls; processes suit CPU-bound work
because each process has its own interpreter and avoids the GIL.
"""
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
import time


def io_task(n: int) -> int:
    time.sleep(0.2)
    return n * n


def cpu_task(n: int) -> int:
    return sum(i * i for i in range(n))


def run_io_tasks(values: list[int], workers: int = 4) -> dict[int, int]:
    """Submit tasks and collect results as each one finishes."""
    results: dict[int, int] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(io_task, v): v for v in values}
        for future in as_completed(futures):
            results[futures[future]] = future.result()
    return results


def run_cpu_tasks(values: list[int], workers: int = 2) -> list[int]:
    """`map` keeps the input order."""
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(cpu_task, values))


if __name__ == "__main__":
    print(run_io_tasks([1, 2, 3, 4, 5]))
    print(run_cpu_tasks([10_000, 20_000, 30_000]))
