# Exercise 5: sum_digits
# --------------------------------------------------------------------------

def sum_digits(n):
    # Base case: a single digit's sum is itself
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


# Exercise 4: BankAccount
# --------------------------------------------------------------------------

class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        if balance < 0:
            raise ValueError("balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance:.2f})"


# Exercise 1: word_count
# --------------------------------------------------------------------------

def word_count(text):
    counts = {}
    for word in text.split():
        word = word.lower()
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    # Exercise 5 demo
    print(sum_digits(1234))  # 10
    print(sum_digits(9045))  # 18
    print(sum_digits(7))     # 7
    print(sum_digits(0))     # 0

    # Exercise 4 demo
    acct = BankAccount("Ann", 100)
    acct.deposit(50)
    acct.withdraw(30)
    print(acct.balance)  # 120
    print(acct)          # BankAccount('Ann', 120.00)
    try:
        acct.withdraw(500)
    except ValueError as e:
        print(f"ValueError: {e}")

    # Exercise 1 demo
    print(word_count("The cat and the hat and THE bat"))
    # {'the': 3, 'cat': 1, 'and': 2, 'hat': 1, 'bat': 1}
    print(word_count(""))
    # {}
