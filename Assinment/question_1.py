"""
Question 1: Design a Bank Account Class (15 Marks)

Problem Description:
Create a Python class that represents a simple bank account.
The class should support depositing and withdrawing money while maintaining the account balance.

Create a class named BankAccount with the following requirements:
Instance Variables:
account_holder (string)
balance (integer or float)

Methods:
deposit(amount) -> adds amount to balance
withdraw(amount) -> subtracts amount if sufficient balance exists
get_balance() -> returns current balance

Withdrawal should not be allowed if amount is greater than available balance.


Example Usage:
acc = BankAccount("John", 1000)
acc.deposit(500)
acc.withdraw(300)
print(acc.get_balance())

Output:
1200

Constraints:
- Balance should never become negative
- Do not print inside methods (return values only)
- Amount must be positive
- Negative deposit should not be allowed
- Negative withdrawal should not be allowed

Evaluation Rubric (15 Marks):
All test cases successful -> 12 marks
Code logic and readability -> 3 marks

Implement the below class - BankAccount

"""

class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False
    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False
    def get_balance(self):
        return self.balance
acc = BankAccount("Abhinav", 1000)
# acc.deposit(5000)
acc.withdraw(3000)
print(acc.get_balance())