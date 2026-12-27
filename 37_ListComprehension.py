# 37_ListComprehension.py
# Description: Uses list comprehension to filter numbers greater than 15
# Author: Kushal Karre
# Date: 2026-12-27

'''
Create a program that
1. Has a list of numbers: [5, 10, 15, 20, 25]
2. Uses a list comprehension to create a new list with only numbers greater
than 15
3. Prints the new list
'''

listValue = [5,10,15,20,25]

outputlist = [value for value in listValue if value > 15]

print(outputlist)