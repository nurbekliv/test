# from abc import ABC, abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r
#     def area(self):
#         return 3.14 * self.r**2

# c=Circle(5)





from abc import ABC, abstractmethod

# Abstract class → Bank hisobi shabloni
class BankAccount(ABC):
    bank_name = "Olim Bank"  # class attribute

    def __init__(self, owner, balance):
        self.owner = owner            # public
        self._balance = balance       # protected
        self.__transactions = []      # private

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def get_transactions(self):
        return self.__transactions.copy()  # private ma'lumotni olish

    def _add_transaction(self, transaction):
        self.__transactions.append(transaction)  # private

    def __str__(self):
        return f"{self.owner}'s account at {self.bank_name} has balance {self._balance}"

    # Operator overloading: + bilan balans qo‘shish
    def __add__(self, other):
        return self._balance + other._balance

# Subclass: Oddiy bank hisobi
class SavingsAccount(BankAccount):
    def deposit(self, amount):
        self._balance += amount
        self._add_transaction(f"Deposited {amount}")  # extend: private method ishlatildi

    def withdraw(self, amount):
        if amount > self._balance:
            print("Insufficient funds")
        else:
            self._balance -= amount
            self._add_transaction(f"Withdrew {amount}")

# Subclass: Premium bank hisobi, override va extend misol
class PremiumAccount(SavingsAccount):
    def withdraw(self, amount):
        print(f"Processing premium withdrawal for {self.owner}...")
        super().withdraw(amount)  # extend: ota class metodini ishlatdi
        if amount > 1000:
            print("Premium withdrawal bonus applied!")

# Polymorphism misoli
accounts = [
    SavingsAccount("Ali", 5000),
    PremiumAccount("Olim", 20000)
]

# Deposit va withdraw amallari
for acc in accounts:
    acc.deposit(1000)
    acc.withdraw(1500)
    print(acc)  # __str__ ishlatilmoqda

# Operator overloading
total_balance = accounts[0] + accounts[1]
print("Total balance of first two accounts:", total_balance)

# Private transactions ga tashqaridan to‘g‘ridan-to‘g‘ri kira olmaymiz
# print(accounts[0].__transactions)  # ERROR
print("Transactions for Ali:", accounts[0].get_transactions())
