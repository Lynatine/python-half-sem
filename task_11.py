from multiprocessing import Process, Queue
from concurrent.futures import ProcessPoolExecutor
from common import benchmark, FAST
import math

def calculate_factorial(number):
    return math.factorial(number)

def worker(index, number, queue):
    try:
        queue.put((index, calculate_factorial(number), None))
    except Exception as e:
        queue.put((index, None, str(e)))

def processes(numbers):
    queue = Queue()
    workers = [Process(target=worker, args=(i, n, queue)) for i, n in enumerate(numbers)]
    for p in workers:
        p.start()
    rows = sorted(queue.get() for _ in workers)
    for p in workers:
        p.join()
    queue.close()
    return [value if error is None else error for _, value, error in rows]

def pool(numbers):
    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(calculate_factorial, n) for n in numbers]
        results = []
        for f in futures:
            try:
                results.append(f.result())
            except Exception as e:
                results.append(str(e))
        return results

if __name__ == "__main__":
    numbers = list(range(100, 120)) if FAST else list(range(10000, 30000, 1000))
    a, _ = benchmark("Последовательно", lambda: [calculate_factorial(n) for n in numbers])
    b, _ = benchmark("Отдельные процессы", lambda: processes(numbers))
    c, _ = benchmark("Пул процессов", lambda: pool(numbers))
    assert a == b == c
    print("Результаты (длины в битах):", [x.bit_length() for x in a])
    print("Пул переиспользует процессы вместо запуска нового для каждой задачи.")
