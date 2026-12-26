# 34_MultipleInheritance.py
# Description: Demonstrates multiple inheritance by combining attributes and methods from multiple base classes
# Author: Kushal Karre
# Date: 2026-12-25

'''
Create the following classes: Herbivore, Carnivore, Omnivore with some
attributes & methods. Then create a class that inherits from all the above
classes to showcase how multiple inheritance works.
'''

class Herbivore:

    def __init__(self):
        print("\nI eat plant")

class Carnivore:

    def __init__(self):
        print("\nI eat animal")

class Omnivore(Carnivore, Herbivore):

    def __init__(self):
        Carnivore.__init__(self)
        Herbivore.__init__(self)

class Bear(Omnivore):

    def __init__(self):
        print("\nI am bear")
        Omnivore.__init__(self)

bear = Bear()