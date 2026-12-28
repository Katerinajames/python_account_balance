
class Account:
    def __init__(self, balance):
        self.set_balance(balance)

    def set_balance(self, balance):
        if balance >= 0:
            self.balance = balance
        else:
            raise ValueError("Invalid balance value: %.2f" % balance)

    def get_balance(self):
        return self.balance

    def credit(self, amount):
        if amount > 0:
            self.balance = self.get_balance() + amount
        else:
            raise ValueError("Invalid deposit value: %.2f" % amount)

print("-----------------------------------------")
a = Account(23)
print("ACCOUNT BALANCE BEFORE MONEY DEPOSIT")
print("Our initial balance is %.2f" % a.get_balance())

print("ACCOUNT BALANCE AFTER MONEY DEPOSIT")
d = float(input("Enter deposit\n"))
a.credit(d)
print("Our balance after our deposit is %.2f" % a.get_balance())
