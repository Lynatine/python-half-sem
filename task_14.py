from multiprocessing import Process, Value, Queue
from contextlib import nullcontext
import time
from common import benchmark

def worker(balance, protected, queue):
    success = 0
    lock = balance.get_lock() if protected else nullcontext()
    for _ in range(100):
        with lock:
            old = balance.value
            if old >= 100:
                time.sleep(0.0001)
                balance.value = old - 100
                success += 1
    queue.put(success)

def run(protected):
    balance = Value("i", 100000, lock=protected)
    queue = Queue()
    processes = [Process(target=worker, args=(balance, protected, queue)) for _ in range(10)]
    for p in processes:
        p.start()
    success = sum(queue.get() for _ in processes)
    for p in processes:
        p.join()
    queue.close()
    expected = 100000 - success*100
    print("Успешно:", success, "отказов:", 1000-success,
          "баланс:", balance.value, "ожидалось:", expected)
    if protected:
        assert balance.value == expected == 0

if __name__ == "__main__":
    benchmark("Без блокировки", lambda: run(False))
    benchmark("С блокировкой", lambda: run(True))
    print("Без блокировки процессы могут перезаписывать изменения друг друга.")
