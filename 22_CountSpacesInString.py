# 22_CountSpacesInString.py
# Description: Count the number of spaces in a user-entered string
# Author: Kushal Karre
# Date: 2026-12-22

'''
Write a program that takes a string from the user and prints the number of
spaces in the string
'''

# input_string = input("Enter a string: ")
# space_count = input_string.count(' ')


input_string = input("Enter a string")
space_count = 0

for letter in input_string:
    if(letter == " "):
        space_count+=1

print("\n Number of spaces in word is :",space_count)