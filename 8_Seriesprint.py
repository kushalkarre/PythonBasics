# 8_Seriesprint.py
# Description: Demonstrates use of conditional statements
# Author: Kushal Karre
# Date: 2026-12-15

"""
Write a function that takes two integers and and prints all even
numbers between them (inclusive)
"""
first_num = int(input("Enter first number"))
second_num = int(input("Enter second number"))

for var in range(first_num,second_num+1):
    if(var%2 ==0):
        print(var)



