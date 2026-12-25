from threading import Thread, Lock
from queue import Queue
from common import pause

orders = Queue()
done = []
lock = Lock()

def producer(number):
    for i in range(5):
        order = (number * 5 + i, "Товар " + str(i), i + 1)
        orders.put(order)
        print("Создан:", order)

def consumer():
    while True:
        order = orders.get()
        try:
            if order is None:
                return
            pause(0.2)
            print("Обработан:", order)
            with lock:
                done.append(order[0])
        finally:
            orders.task_done()

if __name__ == "__main__":
    consumers = [Thread(target=consumer) for _ in range(3)]
    producers = [Thread(target=producer, args=(i,)) for i in range(2)]
    for t in consumers + producers:
        t.start()
    for t in producers:
        t.join()
    for _ in consumers:
        orders.put(None)
    orders.join()
    for t in consumers:
        t.join()
    assert sorted(done) == list(range(10))
    print("Queue синхронизирует операции добавления и получения.")
