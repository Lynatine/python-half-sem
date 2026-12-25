import asyncio
import time
from common import SCALE, benchmark

async def worker(name, blocking):
    print(name, "START")
    if blocking:
        time.sleep(3*SCALE)
    else:
        await asyncio.sleep(3*SCALE)
    print(name, "END")
    return name

async def worker_a(blocking):
    return await worker("a", blocking)

async def worker_b(blocking):
    return await worker("b", blocking)

async def run(blocking):
    return await asyncio.gather(worker_a(blocking), worker_b(blocking))

if __name__ == "__main__":
    a, _ = benchmark("time.sleep", lambda: asyncio.run(run(True)))
    b, _ = benchmark("asyncio.sleep", lambda: asyncio.run(run(False)))
    assert a == b
    print("time.sleep блокирует поток событийного цикла; asyncio.sleep передает управление.")
