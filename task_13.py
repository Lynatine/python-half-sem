from multiprocessing import Process, Pipe, Queue
import random

def stats(data):
    return sum(data), sum(data)/len(data), min(data), max(data)

def pipe_first(conn):
    data = [random.randint(1, 100) for _ in range(100)]
    conn.send(data)
    result = conn.recv()
    assert result == stats(data)
    print("Pipe:", result)
    conn.close()

def pipe_second(conn):
    conn.send(stats(conn.recv()))
    conn.close()

def queue_first(requests, responses):
    data = [random.randint(1, 100) for _ in range(100)]
    requests.put(data)
    result = responses.get()
    assert result == stats(data)
    print("Queue:", result)

def queue_second(requests, responses):
    responses.put(stats(requests.get()))

if __name__ == "__main__":
    a, b = Pipe()
    p = Process(target=pipe_first, args=(a,))
    q = Process(target=pipe_second, args=(b,))
    p.start()
    q.start()
    a.close()
    b.close()
    p.join()
    q.join()
    assert p.exitcode == q.exitcode == 0
    requests, responses = Queue(), Queue()
    p = Process(target=queue_first, args=(requests, responses))
    q = Process(target=queue_second, args=(requests, responses))
    p.start()
    q.start()
    p.join()
    q.join()
    requests.close()
    responses.close()
    assert p.exitcode == q.exitcode == 0
    print("Pipe соединяет две стороны; Queue удобна для нескольких производителей и потребителей.")
