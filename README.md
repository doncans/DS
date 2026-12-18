# Python Concurrency and Core Concepts

Small, focused Python examples of the language features and concurrency tools that come up most in backend work.

| File | What it shows |
|------|---------------|
| `decorators_ex.py` | Timing and retry decorators with `functools.wraps` |
| `generators_exp.py` | Generators, lazy evaluation and batching with `yield` |
| `iterators_exp.py` | The iterator protocol (`__iter__` and `__next__`) |
| `fib.py` | Infinite Fibonacci sequence with a generator |
| `caching.py` | Memoization with `functools.lru_cache` and a custom decorator |
| `context_managers.py` | Context managers as a class and with `contextlib` |
| `threading_example.py` | Running work in parallel threads |
| `producer_consumer.py` | Producer and consumer threads with `queue.Queue` and a lock |
| `thread_pool_executor.py` | `ThreadPoolExecutor` for I/O work, `ProcessPoolExecutor` for CPU work |
| `asyncio_example.py` | Concurrent coroutines with `asyncio.gather` and timeouts |
| `multiprocessing_ex.py` | Starting worker processes |
| `multiprocessing_pool.py` | Process pools for parallel map |
| `multiprocessing_lock.py` | Locks to protect shared state between processes |
| `sharing_data_bw_process.py` | Passing data between processes with `multiprocessing.Queue` |

## Run

Each file is standalone and uses only the standard library:

```bash
python threading_example.py
```

## Tests

```bash
pip install pytest
pytest
```

Requires Python 3.8 or later.
