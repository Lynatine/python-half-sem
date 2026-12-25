import time
from threading import Thread, Lock
from common import benchmark

counter = 0
lock = Lock()

def increment(protected):
    global counter
    for i in range(100000):
        if protected:
            with lock:
                value = counter
                if i % 100 == 0:
                    time.sleep(0)
                counter = value + 1
        else:
            value = counter
            if i % 100 == 0:
                time.sleep(0)
            counter = value + 1

def run(protected):
    global counter
    counter = 0
    threads = [Thread(target=increment, args=(protected,)) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("Счетчик:", counter)
    if protected:
        assert counter == 500000

if __name__ == "__main__":
    benchmark("Без Lock (с искусственным переключением)", lambda: run(False))
    benchmark("С Lock (с той же задержкой)", lambda: run(True))
    print("Lock не позволяет нескольким потокам одновременно изменять счетчик.")
