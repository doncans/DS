# Python Concurrency and Core Concepts

Small, focused Python examples of the language features and concurrency tools that come up most in backend work.

| File | What it shows |
|------|---------------|
| `decorators_ex.py` | Writing and applying function decorators |
| `generators_exp.py` | Generators and lazy evaluation with `yield` |
| `iterators_exp.py` | The iterator protocol (`__iter__` and `__next__`) |
| `fib.py` | Infinite Fibonacci sequence with a generator |
| `threading_example.py` | Running work in parallel threads |
| `multiprocessing_ex.py` | Starting worker processes |
| `multiprocessing_pool.py` | Process pools for parallel map |
| `multiprocessing_lock.py` | Locks to protect shared state between processes |
| `sharing_data_bw_process.py` | Passing data between processes with `multiprocessing.Queue` |

## Run

Each file is standalone and uses only the standard library:

```bash
python threading_example.py
```

Requires Python 3.8 or later.
