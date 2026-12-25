from threading import Thread, Lock
from contextlib import nullcontext
from common import pause, benchmark

class BankAccount:
    def __init__(self, balance, protected):
        self.balance = balance
        self.lock = Lock() if protected else nullcontext()
        self.journal = []

    def deposit(self, amount):
        with self.lock:
            old = self.balance
            pause(0.01)
            self.balance = old + amount
            self.journal.append(("deposit", amount))

    def withdraw(self, amount):
        with self.lock:
            old = self.balance
            if old >= amount:
                pause(0.01)
                self.balance = old - amount
                self.journal.append(("withdraw", -amount))
            else:
                self.journal.append(("rejected", 0))

def run(protected):
    account = BankAccount(10000, protected)
    threads = ([Thread(target=account.deposit, args=(500,)) for _ in range(5)] +
               [Thread(target=account.withdraw, args=(700,)) for _ in range(10)] +
               [Thread(target=account.withdraw, args=(300,)) for _ in range(5)])
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    expected = 10000 + sum(amount for _, amount in account.journal)
    for operation in account.journal:
        print(operation)
    print("Баланс:", account.balance, "по журналу:", expected)
    if protected:
        assert expected == account.balance >= 0

if __name__ == "__main__":
    benchmark("Без Lock", lambda: run(False))
    benchmark("С Lock", lambda: run(True))
