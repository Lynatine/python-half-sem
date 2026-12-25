import time
from threading import Thread
from common import benchmark, FAST

counter = 0
N = 100000

def increment(delay=False):
    global counter
    for i in range(N):
        if delay:
            value = counter
            # Периодическое переключение демонстрирует потерю обновлений.
            if i % 100 == 0:
                time.sleep(0)
            counter = value + 1
        else:
            counter += 1

def run(delay):
    global counter
    counter = 0
    threads = [Thread(target=increment, args=(delay,)) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("Получено:", counter, "ожидалось:", 500000)
    return counter

if __name__ == "__main__":
    benchmark("Без задержки", lambda: run(False))
    benchmark("С задержкой", lambda: run(True))
    print("Критическая секция: чтение, увеличение и запись общего счетчика.")
