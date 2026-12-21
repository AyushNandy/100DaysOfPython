class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # These are out methods which we are using in order to deposit, withdraw, and show values.
    def deposit(self, amount_desposited):
        self.balance += amount_desposited
    def withdraw(self, amount_withdrawn):
        self.balance -= amount_withdrawn
    def display_balance(self):
        print(self.balance)

ayush_account = BankAccount("Ayush Nandy", 144)
ayush_account.display_balance()
ayush_account.deposit(100)
ayush_account.display_balance()
ayush_account.withdraw(200)
ayush_account.display_balance()