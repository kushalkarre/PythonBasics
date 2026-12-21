# 19_evenoddtuples.py
# Description: Splits a tuple of integers into a tuple of even numbers and a tuple of odd numbers, then prints both
# Author: Kushal Karre
# Date: 2026-12-21

'''
Given a tuple of integers, create:Q4
• A tuple of all even numbers
• A tuple of all odd numbers
'''

touple1 = (11,12,19,14,16,17,18,15,13)

even_numbers = tuple(value for value in touple1 if value % 2 == 0)
odd_numbers = tuple(value for value in touple1 if value % 2 != 0)

print(f'List of Event touple {even_numbers}')
print(f'List of Odd touple {odd_numbers}')
