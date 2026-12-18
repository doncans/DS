import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import asyncio_example  # noqa: E402
import caching  # noqa: E402
import context_managers  # noqa: E402
import producer_consumer  # noqa: E402
import thread_pool_executor  # noqa: E402


def test_fetch_all_keeps_order():
    results = asyncio.run(asyncio_example.fetch_all({"a": 0.02, "b": 0.01}))
    assert results[0].startswith("a") and results[1].startswith("b")


def test_fetch_with_timeout():
    result = asyncio.run(asyncio_example.fetch_with_timeout("slow", delay=0.2, timeout=0.01))
    assert "timed out" in result


def test_thread_pool_results():
    assert thread_pool_executor.run_io_tasks([1, 2, 3]) == {1: 1, 2: 4, 3: 9}


def test_process_pool_keeps_order():
    assert thread_pool_executor.run_cpu_tasks([3, 4]) == [5, 14]


def test_producer_consumer_processes_everything():
    assert producer_consumer.process(list(range(5))) == [0, 2, 4, 6, 8]


def test_context_manager_always_closes():
    log = []
    try:
        with context_managers.managed_resource("conn", log):
            raise ValueError
    except ValueError:
        pass
    assert log == ["open conn", "close conn"]


def test_timer_measures():
    with context_managers.Timer() as t:
        sum(range(1000))
    assert t.elapsed >= 0


def test_caching():
    assert caching.fib(30) == 832040
    assert caching.grid_paths(3, 3) == 6
    assert (3, 3) in caching.grid_paths.cache
