# 21_WordLengthDictionary.py
# Description: Create a dictionary that maps each word to its length
# Author: Kushal Karre
# Date: 2026-12-22

'''
words = ["apple", "banana", "kiwi", "cherry", "mango"]
Create a dictionary that maps each word to its length.
Example:
{"apple": 5, "banana": 6, "kiwi": 4, ...}

'''

listWords = ["apple", "banana", "kiwi", "cherry", "mango"]
dictWordsLength = {}

dictWordsLength = {word: len(word) for word in listWords}

print(dictWordsLength)


