"""Running two tasks in parallel threads.

Threads share memory and suit I/O-bound work. The sleep stands in for
waiting on a network or disk call.
"""
import threading
import time

sqr_result = []
cube_result = []


def cal_sqr(numbers):
    time.sleep(0.2)
    for n in numbers:
        sqr_result.append(n * n)


def cal_cube(numbers):
    time.sleep(0.2)
    for n in numbers:
        cube_result.append(n * n * n)


if __name__ == "__main__":
    numbers = range(1, 100, 3)
    start = time.perf_counter()
    t1 = threading.Thread(target=cal_sqr, args=(numbers,))
    t2 = threading.Thread(target=cal_cube, args=(numbers,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    # Both threads write into this process's lists, so the results are visible here.
    print(sqr_result[:5], cube_result[:5])
    print(f"Threads done in {time.perf_counter() - start:.2f} s")
