import asyncio
from threading import Thread
from multiprocessing import Process, Queue
from common import benchmark, FAST

def calculate(number):
    result = 0
    for _ in range(3):
        for i in range(1,number+1):
            result += i*i + i*i*i
    return result

def thread_worker(index, number, results):
    results[index] = calculate(number)

def threads(numbers):
    results = [None] * len(numbers)
    workers = [Thread(target=thread_worker,args=(i,n,results)) for i,n in enumerate(numbers)]
    for t in workers:
        t.start()
    for t in workers:
        t.join()
    return results

def process_worker(index, number, queue):
    queue.put((index, calculate(number)))

def processes(numbers):
    queue = Queue()
    workers = [Process(target=process_worker,args=(i,n,queue)) for i,n in enumerate(numbers)]
    for p in workers:
        p.start()
    results = sorted(queue.get() for _ in workers)
    for p in workers:
        p.join()
    queue.close()
    return [value for _, value in results]

async def async_calculate(number):
    return calculate(number)

async def async_run(numbers):
    return await asyncio.gather(*(async_calculate(n) for n in numbers))

if __name__ == "__main__":
    numbers = [1000,2000,3000,4000] if FAST else [1000000,1500000,2000000,2500000]
    a, _ = benchmark("Последовательно", lambda: [calculate(n) for n in numbers])
    b, _ = benchmark("Потоки", lambda: threads(numbers))
    c, _ = benchmark("Процессы", lambda: processes(numbers))
    d, _ = benchmark("Asyncio", lambda: asyncio.run(async_run(numbers)))
    print("Результаты:", a)
    assert a == b == c == d
    print("В обычном CPython GIL ограничивает параллельность Python-потоков; процессы подходят для CPU-bound.")
