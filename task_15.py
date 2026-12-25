import asyncio
import time
from common import SCALE, benchmark, timeline

async def task(name, seconds, origin, results):
    start = time.perf_counter() - origin
    print(name, "START")
    await asyncio.sleep(seconds*SCALE)
    end = time.perf_counter() - origin
    print(name, "END")
    results.append((name, start, end))

async def task_a(origin, results):
    await task("task_a", 3, origin, results)

async def task_b(origin, results):
    await task("task_b", 5, origin, results)

async def run(concurrent):
    origin = time.perf_counter()
    results = []
    if concurrent:
        await asyncio.gather(task_a(origin, results), task_b(origin, results))
    else:
        await task_a(origin, results)
        await task_b(origin, results)
    timeline(results)
    assert len(results) == 2

if __name__ == "__main__":
    benchmark("Последовательно", lambda: asyncio.run(run(False)))
    benchmark("Конкурентно", lambda: asyncio.run(run(True)))
    print("Как в задаче 1, ожидания перекрываются. Корутины работают в одном потоке.")
