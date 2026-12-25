from threading import Thread, Lock, RLock

class BankAccount:
    def __init__(self, lock):
        self.balance = 10000
        self.lock = lock

    def get_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self, amount):
        with self.lock:
            if self.balance < amount:
                return False
            self.balance -= amount
            return True

    def withdraw_with_report(self, amount):
        with self.lock:
            result = self.withdraw(amount)
            balance = self.get_balance()
            print("Успех:", result, "баланс:", balance)

if __name__ == "__main__":
    account = BankAccount(RLock())
    account.withdraw_with_report(1000)
    assert account.get_balance() == 9000
    account = BankAccount(Lock())
    t = Thread(target=account.withdraw_with_report, args=(1000,), daemon=True)
    t.start()
    t.join(timeout=1)
    print("Deadlock с Lock:", t.is_alive())
    assert t.is_alive()
    print("RLock допускает повторный захват блокировки тем же потоком.")
