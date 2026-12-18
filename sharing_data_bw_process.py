"""Passing data between processes with multiprocessing.Queue.

A list filled inside a child process stays in the child's memory. A
multiprocessing.Queue is shared between processes, so the parent can read
what the child put on it. (queue.Queue is the thread-only equivalent.)
"""
import multiprocessing


def cal_sqr(numbers, q):
    for n in numbers:
        q.put(n * n)


if __name__ == "__main__":
    numbers = range(10)
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=cal_sqr, args=(numbers, q))
    p.start()
    results = [q.get() for _ in numbers]
    p.join()
    print(results)
