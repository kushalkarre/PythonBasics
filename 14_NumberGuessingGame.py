# 14_NumberGuessingGame.py
# Description: Compares a guess with a secret number
# Author: Kushal Karre
# Date: 2026-12-16

import random
import math

random_number =  random.randint(1,100)

choicesNeeded = 0

while True :
    
    guess_number = int(input("Enter a number to guess"))
    choicesNeeded+=1
    
    if(guess_number == random_number) :
        print("Correct You used :",choicesNeeded,"chances")
        break;
    if(guess_number>random_number):
        print("Your Guess is High")
    if(guess_number<random_number):
        print("Your Guess is Low")


    
