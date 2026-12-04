
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
        self.__history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
        else:
            self.__balance += amount
            self.__history.append("Deposited Rs. " + str(amount))

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            self.__history.append("Withdrawn Rs. " + str(amount))

    def get_balance(self):
        return self.__balance

    def show_history(self):
        for transaction in self.__history:
            print(transaction)


# Create a bank account with Rs. 10000
account1 = BankAccount(10000)

# Deposit Rs. 2000
account1.deposit(2000)

# Withdraw Rs. 3000
account1.withdraw(3000)

# Try to withdraw more than the balance
account1.withdraw(15000)

# Display current balance
print("Current Balance: Rs.", account1.get_balance())

# Display transaction history
print("Transaction History:")
account1.show_history()
