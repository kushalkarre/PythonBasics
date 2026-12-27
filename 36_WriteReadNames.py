# 36_WriteReadNames.py
# Description: Writes five user-entered names to names.txt and reads and prints them
# Author: Kushal Karre
# Date: 2026-12-27

'''
 Create a program that
1. Opens a file in write mode"names.txt"
2. Writes 5 names (one per line) entered by the user
3. Then opens the same file in read mode and prints all names
'''

with open("names.txt","w") as file:

    for value in range(5):

        str_name = input("Enter a name")

        readbuffer = file.write(str_name+"\n")

with open("names.txt","r") as file :

    for name in file :
        print(name.strip())
        
