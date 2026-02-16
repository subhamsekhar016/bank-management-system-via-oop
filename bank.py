from abc import ABC, abstractmethod
class Account(ABC):
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    def deposit(self,amount):
         self.__balance += amount
         return self.__balance
    def withdraw(self,amount):
        if(amount <= self.__balance):
            self.__balance -= amount
            return self.__balance
        else:
            return "Insufficient Balance"
    def get_balance(self):
        return self.__balance
    @abstractmethod
    def calculate_interest(self):
        pass
class SavingsAccount(Account):
    def calculate_interest(self):
        return self.get_balance() * 0.05
class CurrentAccount(Account):
    def calculate_interest(self):
        return self.get_balance() * 0.02
name = input("Enter the account holder's name : ")
balance = float(input("Enter the initial balance : "))
s = SavingsAccount(name,balance)
c = CurrentAccount(name,balance)
print("Saving Account : ")
print(f"Initial balance for {s.name} : {s.get_balance()}")
deposit_amount = float(input("Enter the amount to be deposited : "))
print(f"Balance after deposit : {s.deposit(deposit_amount)}")
withdraw_amount = float(input("Enter the amount to be withdrawn : "))
print(f"Balance after withdrawal : {s.withdraw(withdraw_amount)}")
print(f"Interest earned on savings account : {s.calculate_interest()}")
print("\n")
print("Current Account : ")
print(f"Initial balance for {c.name} : {c.get_balance()}")
deposit_amount = float(input("Enter the amount to be deposited : "))
print(f"Balance after deposit : {c.deposit(deposit_amount)}")
withdraw_amount = float(input("Enter the amount to be withdrawn : "))
print(f"Balance after withdrawal : {c.withdraw(withdraw_amount)}")
print(f"Interest earned on current account : {c.calculate_interest()}")