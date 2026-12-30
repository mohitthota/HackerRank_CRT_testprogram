class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        return True

    @property
    def balance(self):
        return self.__balance


starting_balance = int(input())
n = int(input())

account = BankAccount(starting_balance)

for i in range(n):
    operation, amount = input().split()
    amount = int(amount)

    if operation == "deposit":
        success = account.deposit(amount)
    else:
        success = account.withdraw(amount)

    if success:
        print("Done")
    else:
        print("Rejected")

print("Balance:", account.balance)

if isinstance(BankAccount.balance, property) and BankAccount.balance.fset is None:
    print("Protected")
else:
    print("Not protected")
