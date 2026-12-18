"""Starting worker processes.

Each process has its own memory, so module-level lists filled inside a
child are not visible to the parent. See sharing_data_bw_process.py for
how to send results back.
"""
import multiprocessing
import time


def cal_sqr(numbers):
    result = []
    for n in numbers:
        time.sleep(0.1)
        result.append(n * n)
    print("squares:", result)


def cal_cube(numbers):
    result = []
    for n in numbers:
        time.sleep(0.1)
        result.append(n * n * n)
    print("cubes:", result)


if __name__ == "__main__":
    numbers = range(1, 30, 3)
    start = time.perf_counter()
    p1 = multiprocessing.Process(target=cal_sqr, args=(numbers,))
    p2 = multiprocessing.Process(target=cal_cube, args=(numbers,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print(f"Processes done in {time.perf_counter() - start:.2f} s")
