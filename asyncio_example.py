"""Run I/O-bound work concurrently with asyncio.

Three simulated network calls run at the same time, so the total time is close
to the slowest call rather than the sum of all three.
"""
import asyncio
import time


async def fetch(name: str, delay: float) -> str:
    """Pretend to call a remote service that takes `delay` seconds."""
    await asyncio.sleep(delay)
    return f"{name} done in {delay:.1f}s"


async def fetch_all(jobs: dict[str, float]) -> list[str]:
    """Run every job concurrently and return results in the same order."""
    return await asyncio.gather(*(fetch(name, delay) for name, delay in jobs.items()))


async def fetch_with_timeout(name: str, delay: float, timeout: float) -> str:
    """Give up on a call that takes longer than `timeout` seconds."""
    try:
        return await asyncio.wait_for(fetch(name, delay), timeout=timeout)
    except asyncio.TimeoutError:
        return f"{name} timed out after {timeout:.1f}s"


if __name__ == "__main__":
    start = time.perf_counter()
    for line in asyncio.run(fetch_all({"users": 1.0, "orders": 0.5, "payments": 0.8})):
        print(line)
    print(f"total: {time.perf_counter() - start:.2f}s")
    print(asyncio.run(fetch_with_timeout("reports", delay=2.0, timeout=0.5)))
