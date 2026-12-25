import asyncio
import random
from common import SCALE, benchmark

async def run(limit, delays):
    semaphore = asyncio.Semaphore(limit)
    active = maximum = 0

    async def process_order(order_id, delay):
        nonlocal active, maximum
        async with semaphore:
            active += 1
            maximum = max(maximum, active)
            print("Начало:", order_id, "в работе:", active)
            try:
                await asyncio.sleep(delay*SCALE)
                return order_id
            finally:
                active -= 1
                print("Конец:", order_id, "в работе:", active)

    results = await asyncio.gather(*(process_order(i,d) for i,d in enumerate(delays,1)))
    print("Максимум:", maximum)
    assert len(results) == 15 and maximum <= limit

if __name__ == "__main__":
    delays = [random.uniform(1,4) for _ in range(15)]
    for limit in (1,3,5,15):
        benchmark(f"Лимит {limit}", lambda: asyncio.run(run(limit,delays)))
    print("Семафор ограничивает количество одновременно выполняемых операций.")
