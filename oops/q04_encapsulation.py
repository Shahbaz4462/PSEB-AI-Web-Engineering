# PSEB AI Web Engineering - OOP
# Q4: Encapsulation (private variable)
# Muhammad Shahbaz - IUB (SE 4M)
#
# Encapsulation means hiding the internal data of a class.
# A variable starting with double underscore __ is private,
# so it can only be changed through methods of the class.

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance   # private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print("Deposited: Rs.", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            print("Withdrawn: Rs.", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


if __name__ == "__main__":
    account = BankAccount("Muhammad Shahbaz", 5000)

    print("Account Holder:", account.account_holder)
    print("Starting Balance: Rs.", account.get_balance())

    account.deposit(2000)
    account.withdraw(1500)
    account.withdraw(10000)   # more than balance

    print("Final Balance: Rs.", account.get_balance())

    # print(account.__balance)   # this will give an error (private)
