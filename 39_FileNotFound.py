# 39_FileNotFound.py
# Description: Attempts to open data.txt and handles the error if the file is missing
# Author: Kushal Karre
# Date: 2026-12-27

'''
Write a program that tries to open "data.txt" in read mode. If the file does not
exist, catch the exception and print "File not found!".
'''

file = None

try:
    file = open("data.txt", "r")
except FileNotFoundError:
    print("File not found!")
else:
    print("File opened successfully!")
finally:
    if file is not None:
        file.close()