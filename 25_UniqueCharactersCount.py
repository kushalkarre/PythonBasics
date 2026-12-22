# 25_UniqueCharactersCount.py
# Description: Count and display unique characters in a user-entered string
# Author: Kushal Karre
# Date: 2026-12-22

'''
Ask the user for a string and print
• All unique characters
• The count of unique characters
'''

user_input = input("Enter a string: ")
unique_chars = set(user_input)

print(f"Unique characters: {sorted(unique_chars)}")
print(f"Count of unique characters: {len(unique_chars)}")    
