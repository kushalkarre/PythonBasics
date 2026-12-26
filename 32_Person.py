# 32_Person.py
# Description: Demonstrates constructor overloading with default parameters for the Person class
# Author: Kushal Karre
# Date: 2026-12-25

'''
Create a class Person that allows the constructor to work with
• name only
• name + age
• name + age + address
As direct constructor overloading (multiple constructors) are not allowed but
we have to use default parameters to simulate constructor overloading.
'''

class Person :
    
    def __init__(self, name, age = None, address = None) :
        self.name = name
        self.age = age
        self.address = address

person1 = Person('Ram')
person2 = Person('Ram', 32)
person3 = Person('Ram', 32, 'Dharmabad')


            