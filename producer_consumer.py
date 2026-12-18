"""Producer and consumer threads sharing a thread-safe queue.

A sentinel value tells each consumer when there is no more work.
"""
import queue
import threading

SENTINEL = None


def producer(q: queue.Queue, items: list[int], consumers: int) -> None:
    for item in items:
        q.put(item)
    for _ in range(consumers):
        q.put(SENTINEL)


def consumer(q: queue.Queue, results: list[int], lock: threading.Lock) -> None:
    while True:
        item = q.get()
        if item is SENTINEL:
            q.task_done()
            break
        with lock:
            results.append(item * 2)
        q.task_done()


def process(items: list[int], consumers: int = 3) -> list[int]:
    q: queue.Queue = queue.Queue(maxsize=10)
    results: list[int] = []
    lock = threading.Lock()
    workers = [threading.Thread(target=consumer, args=(q, results, lock)) for _ in range(consumers)]
    for w in workers:
        w.start()
    producer(q, items, consumers)
    for w in workers:
        w.join()
    return sorted(results)


if __name__ == "__main__":
    print(process(list(range(10))))
