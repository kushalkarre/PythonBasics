# 24_DuplicateElements.py
# Description: Print all elements that appear more than once in a list
# Author: Kushal Karre
# Date: 2026-12-22

'''
Given a list, print all elements that appear more than once in the list
'''

list_of_nums = [1, 11, 12, 13, 14, 2, 1 ,2, 4, 6, 3, 9, 6, 3, 5, 7, 9, 0, 4, 7, 2]


set_of_duplicates =set()

for value in list_of_nums :
   
    if(list_of_nums.count(value) >1):

        set_of_duplicates.add(value)

print(f"Duplicate elements: {set_of_duplicates}")




















# numbers = [1, 2, 3, 2, 4, 3, 5, 2]
# duplicates = [x for x in set(numbers) if numbers.count(x) > 1]

# print(f"List: {numbers}")
# print(f"Duplicate elements: {duplicates}")
