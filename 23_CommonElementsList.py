# 23_CommonElementsList.py
# Description: Check common and non-common elements between two lists
# Author: Kushal Karre
# Date: 2026-12-22

'''
# share no common elements 
list1 = [1, 2, 3, 4] 
list2 = [5, 6, 7, 8]

# share common elements 
list1 = [1, 2, 3] 
list2 = [3, 4]
'''

list1 = [1, 2, 3, 4]
list2 = [5, 6, 7, 8]

# list1 = [1, 2, 3] 
# list2 = [3, 4]

set1 = set(list1)
set2 = set(list2)

intersectSet = set1.intersection(set2)

print("There exists common elements" if len(intersectSet) else "There is no common elements")


