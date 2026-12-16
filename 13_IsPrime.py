# 13_IsPrime.py
# Description: Checks whether a number is prime
# Author: Kushal Karre
# Date: 2026-12-16

def prime_number_check(input_number) :
    is_prime = True
    for var in range(2, int(input_number/2)):
        if(input_number%var ==0):
            is_prime = False
            print("Entered number is not a prime number")
            break;
    if is_prime :
        print("Entered number is prime number")

input_number= int(input("Enter a number"))

prime_number_check(input_number)
