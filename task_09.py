from multiprocessing import Process, Queue
from common import benchmark, FAST

def calculate(number):
    return sum(i * i for i in range(1, number + 1))

def worker(index, number, queue):
    queue.put((index, calculate(number)))

def parallel(numbers):
    queue = Queue()
    processes = [Process(target=worker, args=(i, n, queue)) for i, n in enumerate(numbers)]
    for p in processes:
        p.start()
    results = sorted(queue.get() for _ in processes)
    for p in processes:
        p.join()
    queue.close()
    return [value for _, value in results]

if __name__ == "__main__":
    numbers = [1000, 2000, 3000, 4000] if FAST else [1000000, 2000000, 3000000, 4000000]
    a, _ = benchmark("Последовательно", lambda: [calculate(n) for n in numbers])
    b, _ = benchmark("Процессы", lambda: parallel(numbers))
    print(a, b)
    assert a == b
    print("Для маленьких задач затраты на запуск процессов могут превышать выигрыш.")
