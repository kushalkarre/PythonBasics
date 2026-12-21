# 17_listaverage.py
# Description: Computes the average of a list of integers by summing the values and dividing by the list length, then prints the result
# Author: Kushal Karre
# Date: 2026-12-21

'''
Given a list of integers compute the average of all numbers in the list.
'''

list = [4,6,12,65,89,43]

sum =0 

for value in list:
    sum = sum+value

average = sum/len( list)

print(f'Average of list is {average}')