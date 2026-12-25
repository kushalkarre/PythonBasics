# BankAccount.py
# Description: A simple BankAccount class with deposit, withdrawal, and balance check functionality
# Author: Kushal Karre
# Date: 2026-12-25

'''
BankAccount Class
This module implements a basic bank account system that allows users to:
- Create an account with an account number and owner name
- Deposit money into the account
- Withdraw money from the account (with balance validation)
- Check the current balance
'''

class BankAccount :

    def __init__(self, account_number, owner_name) :
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = 0

    def depositAmount(self, amount):
        """Deposit money into the account."""
        self.balance = self.balance + amount

    def withdrawAmount(self, amount):
        """Withdraw money from the account if sufficient balance exists."""
        if self.balance > amount:
            self.balance -= amount
        else:
            print(f"Insufficient balance. Current balance: {self.balance}")

    def check_balance(self):
        """Display the current account balance."""
        print(f"Your balance is {self.balance}")


bankAccount = BankAccount(12234, 'Kushal')

bankAccount.depositAmount(10_000)

bankAccount.withdrawAmount(1_000)

bankAccount.check_balance()
