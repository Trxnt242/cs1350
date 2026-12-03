Problem 1

def word_count(text):
    counts = {}

    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1

    return counts


print(word_count("The cat and the hat and THE bat"))
print(word_count(""))


Problem 2

def compare_playlists(a, b):
    set_a = set(a)
    set_b = set(b)

    return {
        "both": sorted(set_a & set_b),
        "only_a": sorted(set_a - set_b),
        "only_b": sorted(set_b - set_a)
    }


a = ["Yesterday", "Imagine", "Hello", "Imagine"]
b = ["Hello", "Respect", "Yesterday", "Jolene"]

print(compare_playlists(a, b))



Problem 3 

import re

def find_phone_numbers(text):
    return re.findall(r"\b\d{3}-\d{3}-\d{4}\b", text)


text = """
Call 303-555-1234 or 720-555-9876 after 5pm.
Office ext. 4521, old fax 303-555-12.
"""

print(find_phone_numbers(text))


problem 4

class BankAccount:

    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance:.2f})"


acct = BankAccount("Ann", 100)

acct.deposit(50)
acct.withdraw(30)

print(acct.balance)
print(acct)


Problem 5

def sum_digits(n):

    if n < 10:
        return n

    return (n % 10) + sum_digits(n // 10)


print(sum_digits(1234))
print(sum_digits(9045))
print(sum_digits(7))
print(sum_digits(0))
