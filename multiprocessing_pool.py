"""Process pools for parallel map.

Pool.map splits the input across worker processes (map) and gathers the
results in order (reduce). It helps for CPU-bound work.
"""
import time
from multiprocessing import Pool


def sum_of_squares(n):
    return sum(i * i for i in range(n))


if __name__ == "__main__":
    inputs = range(5000)

    start = time.perf_counter()
    with Pool(processes=4) as pool:
        parallel = pool.map(sum_of_squares, inputs)
    print(f"Pool took {time.perf_counter() - start:.2f} s")

    start = time.perf_counter()
    serial = [sum_of_squares(n) for n in inputs]
    print(f"Serial took {time.perf_counter() - start:.2f} s")

    assert parallel == serial
