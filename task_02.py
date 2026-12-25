import time
from threading import Thread, Lock
from concurrent.futures import ThreadPoolExecutor
from common import pause, benchmark

def run(mode):
    active = maximum = 0
    lock = Lock()
    results = []

    def download(number):
        nonlocal active, maximum
        with lock:
            active += 1
            maximum = max(maximum, active)
        start = time.perf_counter()
        print(f"Файл {number}: начало")
        pause(1 + number % 3)
        duration = time.perf_counter() - start
        print(f"Файл {number}: конец")
        with lock:
            active -= 1
        return f"file_{number}", duration

    def save(number):
        result = download(number)
        with lock:
            results.append(result)

    if mode == "seq":
        results = [download(i) for i in range(1, 11)]
    elif mode == "threads":
        threads = [Thread(target=save, args=(i,)) for i in range(1, 11)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    else:
        with ThreadPoolExecutor(max_workers=3) as pool:
            results = list(pool.map(download, range(1, 11)))
    print("Результаты:", sorted(results))
    print("Максимум загрузок:", maximum)
    assert len(results) == 10 and maximum <= {"seq": 1, "threads": 10, "pool": 3}[mode]

if __name__ == "__main__":
    for mode in ("seq", "threads", "pool"):
        benchmark(mode, lambda: run(mode))
    print("Пул ограничивает число одновременно занятых потоков и нагрузку.")
