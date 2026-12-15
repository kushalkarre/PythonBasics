# 7_ConditionalStatement.py 
# Description: Demonstrates use of conditional statements
# Author: Kushal Karre
# Date: 2026-12-15

def calculate_tax(salary):
    tax = 0
    if salary < 30000:
        tax = salary * 0.05
    elif salary >=30000 and salary <=70000:
        tax = salary*0.15
    else:
        tax = salary * 0.25
    return tax 

salary = float(input("Enter you Salary"))

tax = calculate_tax(salary)

print("Your taxable income is",tax)

        

