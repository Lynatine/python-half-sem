import time
from threading import Thread
from common import pause, benchmark, timeline

def task(name, seconds, start, results):
    a = time.perf_counter() - start
    print(name, "START")
    pause(seconds)
    b = time.perf_counter() - start
    print(name, "END")
    results.append((name, a, b))

def task_a(start, results):
    task("task_a", 3, start, results)

def task_b(start, results):
    task("task_b", 5, start, results)

def run(concurrent):
    results = []
    start = time.perf_counter()
    if concurrent:
        threads = [Thread(target=f, args=(start, results)) for f in (task_a, task_b)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    else:
        task_a(start, results)
        task_b(start, results)
    timeline(results)
    assert len(results) == 2

if __name__ == "__main__":
    benchmark("Последовательно", lambda: run(False))
    benchmark("Конкурентно", lambda: run(True))
    print("При ожидании потоки работают с перекрытием интервалов: около 5 вместо 8 секунд.")
