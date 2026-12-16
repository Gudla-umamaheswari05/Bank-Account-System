class BankAccount:

    defaultAccNumber = 1001

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

        self.accountNumber = BankAccount.defaultAccNumber
        BankAccount.defaultAccNumber += 1

    # Deposit Method
    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print("Amount Deposited:", amount)
            print("Current Balance:", self.balance)
        else:
            print("Please enter a valid amount")


account1 = BankAccount("Uma", 5000)

print("Account Holder:", account1.name)
print("Account Number:", account1.accountNumber)
print("Initial Balance:", account1.balance)

account1.deposit(1000)
def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance = self.balance - amount
                print("Withdraw Successful")
                print("Remaining Balance:", self.balance)
            else:
                print("Not enough balance!")
        else:
            print("Please enter a valid amount")
            def getBalance(self):
              print("Current Balance:", self.balance)
              account1.getBalance()