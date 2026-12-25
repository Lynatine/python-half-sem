import random
from multiprocessing import Process, Queue
from common import benchmark, FAST

def process_chunk(data):
    return min(data), max(data), sum(data)

def worker(data, queue):
    queue.put(process_chunk(data))

def combine(results):
    return min(row[0] for row in results), max(row[1] for row in results), sum(row[2] for row in results)

def parallel(chunks):
    queue = Queue()
    processes = [Process(target=worker, args=(chunk, queue)) for chunk in chunks]
    for p in processes:
        p.start()
    results = [queue.get() for _ in processes]
    for p in processes:
        p.join()
    queue.close()
    return combine(results)

if __name__ == "__main__":
    random.seed(42)
    data = [random.randint(1, 1000) for _ in range(10000 if FAST else 10000000)]
    size = len(data) // 4
    chunks = [data[i*size:(i+1)*size] for i in range(4)]
    a, t1 = benchmark("Последовательно", lambda: combine([process_chunk(c) for c in chunks]))
    b, t2 = benchmark("Параллельно", lambda: parallel(chunks))
    print("Результаты:", a, b, "Ускорение:", t1/t2)
    assert a == b == process_chunk(data)
