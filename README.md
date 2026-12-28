---

#  Account.py

A Python program that demonstrates encapsulation with an `Account` class.

### How It Works

The `Account` class stores a balance. The balance is set through `set_balance()`, which checks that it is not negative, and read through `get_balance()`. The `credit()` method adds a deposit to the balance, after checking that the deposit is positive.

### Features

- Class with `__init__` constructor
- Encapsulation with `set_balance()` and `get_balance()`
- Validation with `raise ValueError` for invalid balance
- Validation with `raise ValueError` for invalid deposit
- Deposit with `credit(amount)`

### How to Run

```bash
python account.py
```

### Example

```

ACCOUNT BALANCE BEFORE MONEY DEPOSIT
Our initial balance is 23.00
ACCOUNT BALANCE AFTER MONEY DEPOSIT
Enter deposit
10
Our balance after our deposit is 33.00
```
