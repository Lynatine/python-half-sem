import asyncio
import random
from common import SCALE, benchmark

async def process_order(order_id, delay, started, finished):
    started.append(order_id)
    print("Начало:", order_id)
    await asyncio.sleep(delay*SCALE)
    finished.append(order_id)
    print("Конец:", order_id)
    return order_id, "OK"

async def run(concurrent, delays):
    started, finished = [], []
    if concurrent:
        results = await asyncio.gather(*(process_order(i, d, started, finished) for i,d in enumerate(delays,1)))
    else:
        results = [await process_order(i,d,started,finished) for i,d in enumerate(delays,1)]
    print("Результаты:", results, "начало:", started, "конец:", finished)
    assert sorted(finished) == list(range(1,11))
    return results

if __name__ == "__main__":
    delays = [random.uniform(1,4) for _ in range(10)]
    a, _ = benchmark("Последовательно", lambda: asyncio.run(run(False, delays)))
    b, _ = benchmark("Конкурентно", lambda: asyncio.run(run(True, delays)))
    assert a == b
    print("Длительности различаются, поэтому порядок завершения может отличаться.")
