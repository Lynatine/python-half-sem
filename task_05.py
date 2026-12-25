from threading import Thread, Lock
from contextlib import nullcontext
from common import pause, benchmark

class BankAccount:
    def __init__(self, balance, protected):
        self.balance = balance
        self.lock = Lock() if protected else nullcontext()
        self.results = []

    def withdraw(self, amount):
        with self.lock:
            if amount <= self.balance:
                pause(0.01)
                self.balance -= amount
                success = True
            else:
                success = False
            self.results.append(success)
            print("Снято" if success else "Отказ", amount)

def run(protected):
    account = BankAccount(10000, protected)
    threads = [Thread(target=account.withdraw, args=(1000,)) for _ in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    success = sum(account.results)
    print("Начальный баланс: 10000")
    print("Успешно:", success, "отклонено:", 20-success, "остаток:", account.balance)
    assert account.balance == 10000 - success * 1000
    if protected:
        assert success == 10 and account.balance == 0

if __name__ == "__main__":
    benchmark("Без Lock", lambda: run(False))
    benchmark("С Lock", lambda: run(True))
