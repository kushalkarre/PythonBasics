
# 10_PrintDigits.py
# Description: Demonstrates a method which will print all the digits
# Author: Kushal Karre
# Date: 2026-12-15


def PrintDigits(input_number):
    number = abs(input_number)
    for digit in str(number):
        print(int(digit))

input_number = int(input("Enter a number"));
PrintDigits(input_number)