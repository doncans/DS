"""Locks protect shared state between processes.

Only one process at a time may update the shared balance, the same way
only one person can use a single restroom at a time.
"""
import multiprocessing
import time


def deposit(balance, lock, times=100):
    for _ in range(times):
        time.sleep(0.01)
        with lock:
            balance.value += 1


def withdraw(balance, lock, times=30):
    for _ in range(times):
        time.sleep(0.01)
        with lock:
            balance.value -= 1


if __name__ == "__main__":
    balance = multiprocessing.Value("i", 200)
    lock = multiprocessing.Lock()
    d = multiprocessing.Process(target=deposit, args=(balance, lock))
    w = multiprocessing.Process(target=withdraw, args=(balance, lock))
    d.start()
    w.start()
    d.join()
    w.join()
    print(balance.value)  # always 270 with the lock in place
