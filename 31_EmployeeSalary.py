# 31_EmployeeSalary.py
# Description: Demonstrates an abstract calculate_salary method for Employee subclasses Intern, FullTimeEmployee, and ContractEmployee
# Author: Kushal Karre
# Date: 2026-12-25

'''
Create an class Employee with an abstract method calculate_salary().
Create subclasses Intern, FullTimeEmployee, and ContractEmployee that implement the method differently
'''
from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass

class Intern(Employee):

    def calculate_salary(self):
        return 5000

class FullTimeEmployee(Employee):

    def calculate_salary(self):
        return 50_000

class ContractEmployee(Employee):

    def calculate_salary(self):
        return 30_000


intern = Intern()
full_time_employee = FullTimeEmployee()
contract_employee = ContractEmployee()

print(f"Intern salary: {intern.calculate_salary()}")
print(f"Full-time Employee salary: {full_time_employee.calculate_salary()}")
print(f"Contract Employee salary: {contract_employee.calculate_salary()}")