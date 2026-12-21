# 16_reverstring.py
# Description: Takes a string from the user and checks whether it is a palindrome by comparing it with its reverse
# Author: Kushal Karre
# Date: 2026-12-21

inputstr = input("Enter a string")

reverseStr =   inputstr[::-1]

if(inputstr == reverseStr):
    print("String is Palidrome")
else:
    print("String is not Palidrome")




