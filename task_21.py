import asyncio
import time
from threading import Thread
from concurrent.futures import ThreadPoolExecutor
from common import SCALE, pause, benchmark, timeline

def run(mode):
    origin = time.perf_counter()
    results = []

    def task(i):
        start = time.perf_counter() - origin
        pause(2)
        return str(i), start, time.perf_counter()-origin

    def save(i):
        results.append(task(i))

    async def async_task(i):
        start = time.perf_counter()-origin
        await asyncio.sleep(2*SCALE)
        return str(i), start, time.perf_counter()-origin

    async def async_run():
        return await asyncio.gather(*(async_task(i) for i in range(10)))

    if mode == "seq":
        results = [task(i) for i in range(10)]
    elif mode == "threads":
        threads = [Thread(target=save,args=(i,)) for i in range(10)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    elif mode == "pool":
        with ThreadPoolExecutor(max_workers=10) as pool:
            results = list(pool.map(task, range(10)))
    else:
        results = asyncio.run(async_run())
    timeline(results)
    assert sorted(int(name) for name,_,_ in results) == list(range(10))

if __name__ == "__main__":
    times = {}
    for mode in ("seq", "threads", "pool", "asyncio"):
        _, times[mode] = benchmark(mode, lambda: run(mode))
    print("Способ | Среднее время, сек.")
    for mode, duration in times.items():
        print(f"{mode:10} | {duration:.4f}")
    print("Потоки и asyncio подходят для I/O, пул помогает управлять рабочими потоками.")
