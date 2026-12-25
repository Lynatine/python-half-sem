import random
import asyncio
from common import SCALE, benchmark

async def fetch_data(source_id, delay, fail):
    print("Запрос:", source_id)
    await asyncio.sleep(delay*SCALE)
    if fail:
        raise RuntimeError("Ошибка запроса")
    return source_id, f"Данные {source_id}"

async def run(limit, inputs):
    semaphore = asyncio.Semaphore(limit)

    async def fetch(i, delay, fail):
        async with semaphore:
            return await fetch_data(i, delay, fail)

    results = await asyncio.gather(*(fetch(i,d,f) for i,d,f in inputs), return_exceptions=True)
    successes, errors = [], []
    for (i, _, _), result in zip(inputs, results):
        if isinstance(result, Exception):
            errors.append(i)
        else:
            successes.append(result)
    print("Успех:", successes, "ошибки:", errors)
    assert len(successes) + len(errors) == 10
    return successes, errors

if __name__ == "__main__":
    inputs = [(i, random.uniform(1,5), random.random()<0.3) for i in range(1,11)]
    a, _ = benchmark("Без ограничения", lambda: asyncio.run(run(10,inputs)))
    b, _ = benchmark("Лимит 4", lambda: asyncio.run(run(4,inputs)))
    assert a == b
